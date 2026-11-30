/**
 * Достаёт номер версии из строки вида
 * «PostgreSQL 17.11 on x86_64-pc-linux-musl, compiled by gcc ...».
 */
export function shortVersion(value: string | null | undefined): string {
  if (!value) {
    return '—'
  }

  const match = value.match(/\d+(?:\.\d+)+/)

  return match ? match[0] : value
}
