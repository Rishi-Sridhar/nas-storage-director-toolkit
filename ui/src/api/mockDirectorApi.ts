export type Pool = { name: string; path: string; capacityBytes: number; usedBytes: number; writable: boolean };
export const mockDirectorApi = { getSnapshot: async () => ({ status: 'ready', pools: [
  { name: 'POOL_A', path: '/srv/storage/pool-a', capacityBytes: 10_000_000_000_000, usedBytes: 4_200_000_000_000, writable: true },
  { name: 'POOL_B', path: '/srv/storage/pool-b', capacityBytes: 10_000_000_000_000, usedBytes: 7_100_000_000_000, writable: true },
  { name: 'POOL_C', path: '/srv/storage/pool-c', capacityBytes: 10_000_000_000_000, usedBytes: 2_600_000_000_000, writable: false }
] as Pool[], note: 'Synthetic demo data only' }) };
