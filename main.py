def read_fasta(file_path):
    sequences = []
    with open(file_path, "r") as file:
        seq = ""
        for line in file:
            if line.startswith(">"):
                if seq:
                    sequences.append(seq)
                    seq = ""
            else:
                seq += line.strip()
        if seq:
            sequences.append(seq)
    return sequences


def find_mutations(seq1, seq2):
    mutations = []

    length = min(len(seq1), len(seq2))

    for i in range(length):
        if seq1[i] != seq2[i]:
            mutations.append((i, seq1[i], seq2[i]))

    return mutations


# MAIN PROGRAM
file_path = "data/sample.fasta"

sequences = read_fasta(file_path)

seq1 = sequences[0]
seq2 = sequences[1]

mutations = find_mutations(seq1, seq2)

print("Mutations found:\n")

for pos, a, b in mutations:
    print(f"Position {pos}: {a} → {b}")