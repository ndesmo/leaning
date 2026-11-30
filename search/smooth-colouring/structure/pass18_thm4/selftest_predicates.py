"""Negative controls for the predicates in small_groups.py (each must be able to return False)."""
import small_groups as s
assert s.is_periodic([0, 25, 50], 75) and not s.is_periodic([0, 1, 2], 75)
assert s.is_coset_of_order([4, 19, 34, 49, 64], 75, 5) and not s.is_coset_of_order([0, 1, 2, 3, 4], 75, 5)
# lemma24_ok must reject a pair where neither set lies in a single class mod 3 or 5 (not a factorization)
assert not s.lemma24_ok([0, 1, 2], [0, 7, 11], 75, [3, 5])
assert s.lemma24_ok([0, 3, 6], [0, 7, 11], 75, [3, 5])
# exact cover: {0,1,2} tiles Z9 with exactly 3 translation sets; {0,1,3} does not tile Z9
assert len(s.all_translation_sets((0, 1, 2), 9)) == 3 and s.all_translation_sets((0, 1, 3), 9) == []
# Z_12 is good but has factor {0,1}(+){0,2,4,6,8,10}: C={0,1} aperiodic-> complement must be periodic
assert all(s.is_periodic(A, 12) for A in s.all_translation_sets((0, 1), 12))
print("predicate self-tests passed")
