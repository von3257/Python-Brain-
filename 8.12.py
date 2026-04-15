#8.12
def main():
    genome = input("Enter a genome string:")

    found = False
    start = -1
    for i in range(len(genome) - 2):
        trip = genome[i : i + 3]
        if trip == "ATG":
            start = i + 3
        elif(trip == "TAG" or trip == "TAA" or trip == "TGA") and start != -1:

            gene = genome[start : i]
            if len(gene) % 3 == 0:
                if not found:
                    print("Gene or genes found:")
                    found = True
                print(gene)
                start = -1
    if not found:
        print("No gene or genes found!")

main()