from compare import R, L, F, slug, sim
A = {k: v for k, v in L.items() if F[slug(k)][0] == "A"}
assert len(A) == len(R) == 98
for i, k, omit in [("47", "f25v", {"beast", "snake"}),
                   ("48", "f27r-a", {"three"})]:
    for drop in (set(), omit):
        plant = [" ".join(t for t in field.split() if t not in drop)
                 for field in L[k][:4]]
        score = sim(R[i], plant)
        a_rank = 1 + sum(sim(R[i], v) > score
                         for key, v in A.items() if key != k)
        entry_rank = 1 + sum(sim(v, plant) > score for v in R.values())
        print(i, k, sorted(drop), round(score, 3), a_rank, entry_rank)
