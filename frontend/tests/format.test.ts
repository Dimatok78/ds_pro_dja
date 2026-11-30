import { describe, expect, it } from 'vitest'

import { shortVersion } from '../utils/format'

describe('shortVersion', () => {
  it('выделяет версию из строки PostgreSQL', () => {
    expect(shortVersion('PostgreSQL 17.11 on x86_64-pc-linux-musl')).toBe('17.11')
  })

  it('возвращает прочерк для пустого значения', () => {
    expect(shortVersion(null)).toBe('—')
    expect(shortVersion(undefined)).toBe('—')
    expect(shortVersion('')).toBe('—')
  })

  it('возвращает исходную строку, если версии нет', () => {
    expect(shortVersion('unknown')).toBe('unknown')
  })
})
