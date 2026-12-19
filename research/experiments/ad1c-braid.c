/* AD.1 close: braid orbits on a Nielsen class modulo inner automorphisms (C engine for ad1c-braid.py).
 * Compile (from the repo root):  cc -O2 -o /tmp/ad1c-braid research/experiments/ad1c-braid.c
 * ad1c-braid.py --engine c runs it; the same algorithm as the Python engine in ad1c-braid.py:
 *   canonical form of a tuple = lexicographically least conjugate, taken over the conjugators that send the first
 *   entry to the least element of its class; braid moves sigma_i: (g_i, g_{i+1}) -> (g_{i+1}, g_{i+1}^-1 g_i g_{i+1});
 *   breadth-first search from the witness, then from random seeds (product-one, generating, classes in a random order
 *   of the multiset) outside the orbits found, until the orbits cover exactly T points; more than T is an error.
 * Input (stdin): n r T seed, then the n*n multiplication table (0-based, row x, column y = index of x*y), then the r
 *   witness entries (0-based). Requires n <= 255 and r <= 8.
 * Output: "ORBIT size e_1 .. e_r" (the orbit's canonical first point, 0-based) per orbit, then "DONE orbits tries".
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int n, r;
static int *mt, *inv, *conjt, *minc, *tostart, *tocount, *tolist, *clsize, *clstart, *cllist;
static uint64_t *table; static uint64_t cap, used;
static const uint64_t EMPTY = UINT64_MAX;
static uint64_t rng_state;

static uint64_t rnd(void) { rng_state ^= rng_state >> 12; rng_state ^= rng_state << 25; rng_state ^= rng_state >> 27;
                            return rng_state * 2685821657736338717ULL; }

static uint64_t pack(const int *t) { uint64_t k = 0; for (int i = 0; i < r; i++) k = (k << 8) | (uint64_t)t[i]; return k; }
static void unpack(uint64_t k, int *t) { for (int i = r - 1; i >= 0; i--) { t[i] = (int)(k & 255); k >>= 8; } }

static uint64_t canon(const int *t) {
  uint64_t best = EMPTY;
  int c[8];
  for (int j = 0; j < tocount[t[0]]; j++) {
    int y = tolist[tostart[t[0]] + j];
    for (int i = 0; i < r; i++) c[i] = conjt[t[i] * n + y];
    uint64_t k = pack(c);
    if (k < best) best = k;
  }
  return best;
}

static uint64_t hash64(uint64_t k) { k ^= k >> 33; k *= 0xff51afd7ed558ccdULL; k ^= k >> 33; k *= 0xc4ceb9fe1a85ec53ULL; k ^= k >> 33; return k; }
static int insert(uint64_t k) {          /* 1 if new */
  uint64_t h = hash64(k) & (cap - 1);
  while (table[h] != EMPTY) { if (table[h] == k) return 0; h = (h + 1) & (cap - 1); }
  table[h] = k; used++; return 1;
}
static int contains(uint64_t k) {
  uint64_t h = hash64(k) & (cap - 1);
  while (table[h] != EMPTY) { if (table[h] == k) return 1; h = (h + 1) & (cap - 1); }
  return 0;
}

static int generates(const int *t, int e) {
  static unsigned char seen[256]; static int stack[256];
  memset(seen, 0, (size_t)n); int sp = 0, cnt = 1; seen[e] = 1; stack[sp++] = e;
  while (sp) { int x = stack[--sp]; for (int i = 0; i < r; i++) { int y = mt[x * n + t[i]]; if (!seen[y]) { seen[y] = 1; cnt++; stack[sp++] = y; } } }
  return cnt == n;
}

int main(void) {
  uint64_t T, seed;
  if (scanf("%d %d %llu %llu", &n, &r, (unsigned long long *)&T, (unsigned long long *)&seed) != 4) return 2;
  if (n > 255 || r > 8 || r < 2) { fprintf(stderr, "limits\n"); return 2; }
  rng_state = seed ? seed : 88172645463325252ULL;
  mt = malloc(sizeof(int) * n * n);
  for (int i = 0; i < n * n; i++) if (scanf("%d", &mt[i]) != 1) return 2;
  int w[8]; for (int i = 0; i < r; i++) if (scanf("%d", &w[i]) != 1) return 2;
  int e = -1;
  for (int x = 0; x < n && e < 0; x++) { int ok = 1; for (int y = 0; y < n; y++) if (mt[x * n + y] != y) { ok = 0; break; } if (ok) e = x; }
  inv = malloc(sizeof(int) * n);
  for (int x = 0; x < n; x++) for (int y = 0; y < n; y++) if (mt[x * n + y] == e) { inv[x] = y; break; }
  conjt = malloc(sizeof(int) * n * n);
  for (int x = 0; x < n; x++) for (int y = 0; y < n; y++) conjt[x * n + y] = mt[inv[y] * n + mt[x * n + y]];
  minc = malloc(sizeof(int) * n);
  for (int x = 0; x < n; x++) { int m = n; for (int y = 0; y < n; y++) if (conjt[x * n + y] < m) m = conjt[x * n + y]; minc[x] = m; }
  tostart = malloc(sizeof(int) * n); tocount = malloc(sizeof(int) * n); tolist = malloc(sizeof(int) * n * n);
  int pos = 0;
  for (int x = 0; x < n; x++) { tostart[x] = pos; tocount[x] = 0;
    for (int y = 0; y < n; y++) if (conjt[x * n + y] == minc[x]) { tolist[pos++] = y; tocount[x]++; } }
  /* class element lists, indexed by the least element of the class */
  clsize = calloc((size_t)n, sizeof(int)); clstart = malloc(sizeof(int) * n); cllist = malloc(sizeof(int) * n);
  for (int x = 0; x < n; x++) clsize[minc[x]]++;
  pos = 0; for (int c = 0; c < n; c++) { clstart[c] = pos; pos += clsize[c]; }
  int *fill = calloc((size_t)n, sizeof(int));
  for (int x = 0; x < n; x++) { int c = minc[x]; cllist[clstart[c] + fill[c]++] = x; }
  int prod = e; for (int i = 0; i < r; i++) prod = mt[prod * n + w[i]];
  if (prod != e || !generates(w, e)) { fprintf(stderr, "bad witness\n"); return 3; }
  int wcls[8]; for (int i = 0; i < r; i++) wcls[i] = minc[w[i]];
  cap = 1; while (cap < 2 * T + 16) cap <<= 1;
  table = malloc(sizeof(uint64_t) * cap); for (uint64_t i = 0; i < cap; i++) table[i] = EMPTY; used = 0;
  uint64_t *stack = malloc(sizeof(uint64_t) * (T + 16));
  int t[8], u[8]; long norbits = 0; unsigned long long tries = 0;
  int haveseed = 1; memcpy(t, w, sizeof(int) * r);
  while (used < T) {
    if (!haveseed) {
      /* random product-one generating tuple with classes in a random order */
      int order[8]; memcpy(order, wcls, sizeof(int) * r);
      for (int i = r - 1; i > 0; i--) { int j = (int)(rnd() % (uint64_t)(i + 1)); int z = order[i]; order[i] = order[j]; order[j] = z; }
      tries++;
      int p = e;
      for (int i = 0; i < r - 1; i++) { int c = order[i]; t[i] = cllist[clstart[c] + (int)(rnd() % (uint64_t)clsize[c])]; p = mt[p * n + t[i]]; }
      t[r - 1] = inv[p];
      if (minc[t[r - 1]] != order[r - 1]) continue;
      if (!generates(t, e)) continue;
    }
    haveseed = 0;
    uint64_t start = canon(t);
    if (contains(start)) continue;
    insert(start); uint64_t size = 1, sp = 0; stack[sp++] = start;
    while (sp) {
      uint64_t k = stack[--sp]; unpack(k, u);
      for (int i = 0; i < r - 1; i++) {
        int v[8]; memcpy(v, u, sizeof(int) * r);
        v[i] = u[i + 1]; v[i + 1] = conjt[u[i] * n + u[i + 1]];
        uint64_t c = canon(v);
        if (insert(c)) { size++; stack[sp++] = c; if (used > T) { fprintf(stderr, "orbits exceed T\n"); return 4; } }
      }
    }
    norbits++;
    unpack(start, u);
    printf("ORBIT %llu", (unsigned long long)size); for (int i = 0; i < r; i++) printf(" %d", u[i]); printf("\n");
    fflush(stdout);
  }
  printf("DONE %ld %llu\n", norbits, tries);
  return 0;
}
