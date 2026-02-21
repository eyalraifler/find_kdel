import re


genes ={} # dictionary to hold: key - gene name, value - sequence
name = ""
seq = ""
with open("data/orf_trans_all.fa.txt", 'r') as file:
    for line in file:
        line = line.strip("\n")
        if line[0] == ">":
            if seq != "" and name != "":
                genes[name] = seq
            name = line
            seq = "" 
        elif line != "\n" or None:
            seq += line
            
    if seq != "" and name != "": # to add the last gene in the file
        genes[name] = seq

counter_genes_with_kdel = 0
genes_with_kdel = []

for gene in genes:
    if genes[gene][-5:] == "KDEL*" or genes[gene][-4:] == "KDEL":
        counter_genes_with_kdel += 1
        genes_with_kdel.append(gene)


# Write results to output file
with open("results/kdel_motifs_found.txt", "w") as output_file:
    output_file.write(f"Number of genes with KDEL motif: {counter_genes_with_kdel}\n")
    output_file.write("Gene names with KDEL motif:\n")
    for gene in genes_with_kdel:
        output_file.write(f"{gene}\n")
    
    

print("Finished successfully!")