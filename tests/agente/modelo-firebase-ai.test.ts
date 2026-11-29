// El modelo web arma el historial como lo exigen los modelos Gemini 3:
// functionResponse con rol 'user' y cada functionCall con su
// thoughtSignature. Sin esto la API responde 400 desde la segunda ronda y
// el Agente cae en el mensaje general de error.
import { beforeEach, describe, expect, it, vi } from 'vitest';

const generateContent = vi.fn();

vi.mock('firebase/ai', () => ({
  getAI: () => ({}),
  GoogleAIBackend: class {},
  getGenerativeModel: () => ({ generateContent }),
}));
vi.mock('../../apps/cuentame/src/datos/firebase', () => ({ firebase: {} }));

import { crearModeloFirebaseAI } from '../../apps/cuentame/src/agente/modeloFirebaseAI';

const PETICION_BASE = { instrucciones: 'sistema', herramientas: [] };

function respuestaConLlamada() {
  return {
    response: {
      candidates: [
        {
          content: {
            role: 'model',
            parts: [
              {
                functionCall: { id: 'call_1', name: 'resolverCategoria', args: { texto: 'Comida' } },
                thoughtSignature: 'firma-opaca',
              },
            ],
          },
        },
      ],
      functionCalls: () => [{ id: 'call_1', name: 'resolverCategoria', args: { texto: 'Comida' } }],
      text: () => '',
    },
  };
}

describe('modelo de Firebase AI Logic', () => {
  beforeEach(() => generateContent.mockReset());

  it('devuelve la thoughtSignature de cada llamada como firma', async () => {
    generateContent.mockResolvedValueOnce(respuestaConLlamada());
    const r = await crearModeloFirebaseAI().enviar({
      ...PETICION_BASE,
      mensajes: [{ rol: 'persona', texto: '¿En qué día gasté más en Comida?' }],
    });
    expect(r).toEqual({
      tipo: 'herramientas',
      llamadas: [{ id: 'call_1', nombre: 'resolverCategoria', argumentos: { texto: 'Comida' }, firma: 'firma-opaca' }],
    });
  });

  it('manda los resultados con rol user y la llamada con su thoughtSignature', async () => {
    generateContent.mockResolvedValueOnce({
      response: { candidates: [{ content: { role: 'model', parts: [{ text: 'listo' }] } }], text: () => 'listo' },
    });
    await crearModeloFirebaseAI().enviar({
      ...PETICION_BASE,
      mensajes: [
        { rol: 'persona', texto: '¿En qué día gasté más en Comida?' },
        {
          rol: 'modelo',
          llamadas: [{ id: 'call_1', nombre: 'resolverCategoria', argumentos: { texto: 'Comida' }, firma: 'firma-opaca' }],
        },
        { rol: 'herramienta', resultados: [{ id: 'call_1', nombre: 'resolverCategoria', resultado: { id: 'c1' } }] },
      ],
    });
    const { contents } = generateContent.mock.calls[0][0];
    expect(contents.map((c: { role: string }) => c.role)).toEqual(['user', 'model', 'user']);
    expect(contents[1].parts[0].thoughtSignature).toBe('firma-opaca');
    expect(contents[2].parts[0].functionResponse).toMatchObject({ id: 'call_1', name: 'resolverCategoria' });
  });
});
