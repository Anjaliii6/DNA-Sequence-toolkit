# DNA Sequence Analysis Toolkit

def count_nucleotides(dna):
    print("\nNucleotide Count")
    print("----------------")
    print("A:", dna.count("A"))
    print("T:", dna.count("T"))
    print("G:", dna.count("G"))
    print("C:", dna.count("C"))


def gc_content(dna):
    gc = dna.count("G") + dna.count("C")
    percentage = (gc / len(dna)) * 100
    print(f"\nGC Content: {percentage:.2f}%")


def reverse_complement(dna):
    complement = {
        "A": "T",
        "T": "A",
        "G": "C",
        "C": "G"
    }

    rev_comp = ""

    for nucleotide in reversed(dna):
        rev_comp += complement[nucleotide]

    print("\nReverse Complement:")
    print(rev_comp)


def find_restriction_sites(dna):
    enzymes = {
        "EcoRI": "GAATTC",
        "BamHI": "GGATCC",
        "HindIII": "AAGCTT"
    }

    print("\nRestriction Enzyme Sites")
    print("------------------------")

    found = False

    for enzyme, site in enzymes.items():
        if site in dna:
            position = dna.find(site)
            print(f"{enzyme} site found at position {position}")
            found = True

    if not found:
        print("No restriction sites found.")


def validate_sequence(dna):
    valid_bases = {"A", "T", "G", "C"}

    for base in dna:
        if base not in valid_bases:
            return False
    return True


print("================================")
print(" DNA Sequence Analysis Toolkit ")
print("================================")

dna = input("Enter DNA sequence: ").upper()

if not validate_sequence(dna):
    print("Invalid DNA sequence!")
    print("Only A, T, G and C are allowed.")
    exit()

while True:
    print("\nMenu")
    print("1. Count Nucleotides")
    print("2. Calculate GC Content")
    print("3. Generate Reverse Complement")
    print("4. Find Restriction Sites")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        count_nucleotides(dna)

    elif choice == "2":
        gc_content(dna)

    elif choice == "3":
        reverse_complement(dna)

    elif choice == "4":
        find_restriction_sites(dna)

    elif choice == "5":
        print("Thank you for using the toolkit!")
        break

    else:
        print("Invalid choice. Try again.")