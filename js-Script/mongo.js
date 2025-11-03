'use strict';

// Requer o driver oficial do MongoDB (instale com: npm i mongodb)
const { MongoClient, ObjectId } = require('mongodb');

// Configurações via variáveis de ambiente
const MONGODB_URI = process.env.MONGODB_URI || '';
const MONGODB_DB = process.env.MONGODB_DB || '';
const MONGODB_COLLECTION = process.env.MONGODB_COLLECTION || '';

// Definições de campos permitidos e operadores suportados por campo
// Ajuste conforme sua coleção
const FIELD_DEFS = {
  _id: { type: 'objectId', operators: ['eq', 'in'] },
  name: { type: 'string', operators: ['eq', 'regex'] },
  email: { type: 'string', operators: ['eq', 'regex'] },
  age: { type: 'number', operators: ['eq', 'gte', 'lte'] },
  active: { type: 'boolean', operators: ['eq'] },
  createdAt: { type: 'date', operators: ['gte', 'lte'] },
};

const ALLOWED_SORT_FIELDS = ['_id', 'name', 'email', 'age', 'active', 'createdAt'];
const ALLOWED_PROJECTION_FIELDS = ['_id', 'name', 'email', 'age', 'active', 'createdAt'];

function escapeRegExp(input) {
  return String(input).replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

function isPlainObject(value) {
  return Object.prototype.toString.call(value) === '[object Object]';
}

function parseBoolean(value) {
  if (typeof value === 'boolean') return value;
  if (typeof value === 'string') {
    const v = value.trim().toLowerCase();
    if (v === 'true') return true;
    if (v === 'false') return false;
  }
  throw new Error('Valor booleano inválido');
}

function parseNumber(value) {
  const num = typeof value === 'number' ? value : Number(value);
  if (!Number.isFinite(num)) throw new Error('Número inválido');
  return num;
}

function parseDate(value) {
  if (value instanceof Date && !isNaN(value.getTime())) return value;
  const d = new Date(value);
  if (isNaN(d.getTime())) throw new Error('Data inválida');
  return d;
}

function parseObjectId(value) {
  if (value instanceof ObjectId) return value;
  if (typeof value !== 'string') throw new Error('ObjectId deve ser string');
  const v = value.trim();
  if (!ObjectId.isValid(v)) throw new Error('ObjectId inválido');
  return new ObjectId(v);
}

function ensurePrimitiveForEq(type, value) {
  if (type === 'string') {
    if (typeof value !== 'string') throw new Error('Esperado string');
    return value;
  }
  if (type === 'number') return parseNumber(value);
  if (type === 'boolean') return parseBoolean(value);
  if (type === 'date') return parseDate(value);
  if (type === 'objectId') return parseObjectId(value);
  throw new Error('Tipo não suportado');
}

function buildOperatorFilter(field, def, opsInput) {
  const filter = {};
  const type = def.type;
  if (!isPlainObject(opsInput)) throw new Error('Operadores devem ser um objeto');

  const out = {};
  const allowed = new Set(def.operators);

  if (allowed.has('gte') && opsInput.gte !== undefined) {
    out.$gte = type === 'date' ? parseDate(opsInput.gte) : parseNumber(opsInput.gte);
  }
  if (allowed.has('lte') && opsInput.lte !== undefined) {
    out.$lte = type === 'date' ? parseDate(opsInput.lte) : parseNumber(opsInput.lte);
  }
  if (allowed.has('in') && opsInput.in !== undefined) {
    if (!Array.isArray(opsInput.in)) throw new Error('in deve ser um array');
    const maxIn = 100;
    const raw = opsInput.in.slice(0, maxIn);
    const mapped = raw.map(function (v) {
      if (type === 'objectId') return parseObjectId(v);
      if (type === 'number') return parseNumber(v);
      if (type === 'boolean') return parseBoolean(v);
      if (type === 'date') return parseDate(v);
      if (type === 'string') {
        if (typeof v !== 'string') throw new Error('Valores de string devem ser string');
        return v;
      }
      throw new Error('Tipo não suportado');
    });
    out.$in = mapped;
  }
  if (allowed.has('regex') && opsInput.regex !== undefined) {
    if (typeof opsInput.regex !== 'string') throw new Error('regex deve ser string');
    // Evita injeção em regex e limita a um "contains" case-insensitive
    const safePattern = escapeRegExp(opsInput.regex);
    out.$regex = new RegExp(safePattern, 'i');
  }

  if (Object.keys(out).length === 0) return null;
  filter[field] = out;
  return filter;
}

// Constrói um filtro seguro baseado em FIELD_DEFS e um input controlado
// Formatos aceitos:
// 1) { name: 'Alice', age: 20 }
// 2) { age: { gte: 18, lte: 30 }, name: { regex: 'al' } }
function buildSafeFilter(input) {
  const filter = {};
  if (!input || !isPlainObject(input)) return filter;

  Object.keys(input).forEach(function (key) {
    if (!Object.prototype.hasOwnProperty.call(FIELD_DEFS, key)) return; // ignora campos não permitidos
    if (key.startsWith('$') || key.includes('.')) return; // nunca aceitar operadores diretos ou caminhos aninhados

    const def = FIELD_DEFS[key];
    const value = input[key];

    if (isPlainObject(value)) {
      const opFilter = buildOperatorFilter(key, def, value);
      if (opFilter) Object.assign(filter, opFilter);
      return;
    }

    // igualdade simples (eq) apenas para valores primitivos suportados
    if (!def.operators.includes('eq')) return;
    const eqValue = ensurePrimitiveForEq(def.type, value);
    filter[key] = eqValue;
  });

  return filter;
}

function buildSafeSort(sortInput) {
  if (!sortInput) return undefined;
  const allowed = new Set(ALLOWED_SORT_FIELDS);
  const sort = {};

  if (typeof sortInput === 'string') {
    // Ex.: '-createdAt,name'
    sortInput.split(',').forEach(function (segment) {
      const s = segment.trim();
      if (!s) return;
      const dir = s.startsWith('-') ? -1 : 1;
      const field = s.replace(/^[-+]/, '');
      if (allowed.has(field)) sort[field] = dir;
    });
  } else if (isPlainObject(sortInput)) {
    Object.keys(sortInput).forEach(function (field) {
      if (!allowed.has(field)) return;
      const dir = sortInput[field] === -1 ? -1 : 1;
      sort[field] = dir;
    });
  }

  return Object.keys(sort).length ? sort : undefined;
}

function buildSafeProjection(fieldsInput) {
  if (!fieldsInput) return undefined;
  const allowed = new Set(ALLOWED_PROJECTION_FIELDS);
  const proj = {};

  if (Array.isArray(fieldsInput)) {
    fieldsInput.forEach(function (f) {
      if (allowed.has(f)) proj[f] = 1;
    });
  } else if (typeof fieldsInput === 'string') {
    fieldsInput.split(',').forEach(function (f) {
      const field = f.trim();
      if (allowed.has(field)) proj[field] = 1;
    });
  }

  return Object.keys(proj).length ? proj : undefined;
}

async function getCollection() {
  if (!MONGODB_URI || !MONGODB_DB || !MONGODB_COLLECTION) {
    throw new Error('Defina MONGODB_URI, MONGODB_DB e MONGODB_COLLECTION no ambiente.');
  }
  const client = new MongoClient(MONGODB_URI, {
    // Desencoraja operações perigosas
    directConnection: false,
    serverSelectionTimeoutMS: 5000,
  });
  await client.connect();
  const db = client.db(MONGODB_DB);
  const collection = db.collection(MONGODB_COLLECTION);
  return { client, collection };
}

async function safeFind(params) {
  const filter = buildSafeFilter(params && params.filter);
  const sort = buildSafeSort(params && params.sort);
  const projection = buildSafeProjection(params && params.fields);

  const page = Math.max(1, Number(params && params.page) || 1);
  const limitRaw = Number(params && params.limit) || 20;
  const limit = Math.min(Math.max(1, limitRaw), 100);
  const skip = (page - 1) * limit;

  const { client, collection } = await getCollection();
  try {
    const cursor = collection.find(filter, { projection, sort, skip, limit });
    const docs = await cursor.toArray();
    return docs;
  } finally {
    await client.close();
  }
}

// Exemplo de uso (descomente para testar em um ambiente configurado)
// (async () => {
//   try {
//     const results = await safeFind({
//       filter: {
//         name: { regex: 'alice' },
//         age: { gte: 18, lte: 30 },
//         active: true,
//       },
//       sort: '-createdAt,name',
//       fields: ['_id', 'name', 'email', 'createdAt'],
//       page: 1,
//       limit: 10,
//     });
//     console.log('Resultados:', results);
//   } catch (err) {
//     console.error('Erro na consulta:', err.message);
//   }
// })();

module.exports = {
  safeFind,
  buildSafeFilter,
  buildSafeSort,
  buildSafeProjection,
};


