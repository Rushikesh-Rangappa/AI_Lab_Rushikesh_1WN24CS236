from itertools import combinations

def complement(lit):
    return lit[1:] if lit.startswith('~') else '~' + lit

def show(clause):
    return '{' + ' | '.join(sorted(clause)) + '}' if clause else '{ } (empty clause)'

def resolve(ci, cj):
    resolvents = []
    for lit in ci:
        if complement(lit) in cj:
            new = (ci - {lit}) | (cj - {complement(lit)})
            resolvents.append(frozenset(new))
    return resolvents

def pl_resolution(kb, query):
    clauses = set(kb) | {frozenset([complement(query)])}

    print("Initial clauses:")
    for c in clauses:
        print("  ", show(c))

    step = 1
    while True:
        new = set()
        for ci, cj in combinations(list(clauses), 2):
            for r in resolve(ci, cj):
                if not r:
                    print(f"\nStep {step}: empty clause derived")
                    print("RESULT: KB entails", query, "-> TRUE")
                    return True
                new.add(r)

        if new <= clauses:
            print("\nNo new clauses generated")
            print("RESULT: KB does not entail", query, "-> FALSE")
            return False

        print(f"\nStep {step}: new clauses")
        for c in new - clauses:
            print("  ", show(c))
        clauses |= new
        step += 1

# Knowledge base in CNF: (Q -> P), (P -> ~Q), (Q | R)
kb = [
    frozenset(['~Q', 'P']),
    frozenset(['~P', '~Q']),
    frozenset(['Q', 'R']),
]

query = 'R'
pl_resolution(kb, query)