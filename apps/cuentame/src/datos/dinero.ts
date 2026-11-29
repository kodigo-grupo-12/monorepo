// Formato único de saldos en toda la app: "$ 5400.36" positivo y
// "-$ 4471.78" negativo (signo antes del $, espacio tras el $).
export function formatoSaldo(saldo: number): string {
  const cifra = Math.abs(saldo).toFixed(2);
  return `${saldo < 0 ? '-' : ''}$ ${cifra}`;
}
