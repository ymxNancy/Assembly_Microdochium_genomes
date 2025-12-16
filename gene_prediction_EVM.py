#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import subprocess
from multiprocessing import Pool

def parse_strain_names(name_file):
    name_list = []
    with open(name_file, 'r') as f:
        for line in f:
            line = line.strip()
            name_list.append(line)
    return name_list

def perform_evm(strain_name):
#    cmd_1 = "sed 's/Parent=/ID=/g' /home/zhanghao/graminearum/gene_prediction/homo_based_miniprot/miniprot_result/{0}_miniprot.gff > /home/zhanghao/graminearum/gene_prediction/homo_based_miniprot/miniprot_result/{0}_miniprot.gff3".format(strain_name)
#    subprocess.check_call(cmd_1, shell=True)

    cmd_2 = 'mkdir /home/zhanghao/microdochium/compare_mm_mn/gene_prediction/merged_EVidenceModeler_tmp/{0} && cat /home/zhanghao/microdochium/compare_mm_mn/gene_prediction/rna_based/transdecoder_tmp/{0}/{0}_F00608_transcripts.fasta.transdecoder.genome.gff3 /home/zhanghao/microdochium/compare_mm_mn/gene_prediction/ab_initio_based/braker_analysis/braker3_result/{0}_braker3.gff3 /home/zhanghao/microdochium/compare_mm_mn/gene_prediction/ab_initio_based/glimmerhmm_analysis/{0}_glimmerhmm_evm.gff /home/zhanghao/microdochium/compare_mm_mn/gene_prediction/ab_initio_based/gmes_analysis/{0}_genemark_evm.gff /home/zhanghao/microdochium/compare_mm_mn/gene_prediction/ab_initio_based/snap_analysis/{0}_snap_evm.gff > /home/zhanghao/microdochium/compare_mm_mn/gene_prediction/merged_EVidenceModeler_tmp/{0}/{0}_combined_denovo_transdecoder.gff3 && docker run --rm  -v /home/zhanghao/microdochium:/data -it docker.1ms.run/helrim/evidencemodeler:latest \
   bash -c "cd /data/compare_mm_mn/gene_prediction/merged_EVidenceModeler_tmp/{0} && EVidenceModeler \
               --sample_id {0} \
               --genome /data/compare_mm_mn/repeatmask_analyses/masked_genomes/{0}_whole_genome_v2_soft.fasta \
               --weights /data/compare_mm_mn/scripts/weights_EVM.txt \
               --gene_predictions /data/compare_mm_mn/gene_prediction/merged_EVidenceModeler_tmp/{0}/{0}_combined_denovo_transdecoder.gff3 \
               --protein_alignments /data/compare_mm_mn/gene_prediction/protein_based/miniprot_result/{0}_miniprot.gff3 \
               --transcript_alignments /data/compare_mm_mn/gene_prediction/rna_based/transdecoder_tmp/{0}/{0}_F00608.gff3 \
               --segmentSize 100000 \
               --overlapSize 10000 \
               --CPU 40"'.format(strain_name)
    res = subprocess.check_call(cmd_2, shell=True)
    if res == 0:
        print(strain_name + ' run EVM successfully')
    else:
        print(strain_name + ' run EVM failed')

    cmd_3 = 'cp /home/zhanghao/microdochium/compare_mm_mn/gene_prediction/merged_EVidenceModeler_tmp/{0}/{0}.EVM.gff3 /home/zhanghao/microdochium/compare_mm_mn/gene_prediction/merged_EVidenceModeler_result/'.format(strain_name)
    subprocess.check_call(cmd_3, shell=True)

if __name__ == "__main__":
    #getted_name_list = parse_strain_names('test.txt')
    getted_name_list = parse_strain_names('strain_name.txt')
    
    # Create a multiprocessing Pool
    pool = Pool(2)

    # proces strains_list iterable with pool
    pool.map(perform_evm, getted_name_list)







