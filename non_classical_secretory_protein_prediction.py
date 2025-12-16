#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from multiprocessing import Pool
import subprocess

def get_strain_list():
    strain_list = []
    for strain_num in range(2,246+1):
        strain_list.append(strain_num)
    return strain_list


def replace_protein_name(strain_num):
    if strain_num == 246:
        cmd = 'sed "s/transcript:FGRAMPH1_//g" /home/yangmeixin/asiaticum/fa_pangenome_246_ph1_group_55/asiaticum_db/proteins/proteins_{0}.fasta > /home/yangmeixin/asiaticum/secretory_protein_prediction/renamed_proteins/proteins_{0}_renamed.fasta'.format(strain_num)
    else:
        cmd = 'sed -re "s/Fasi[0-9]+_//g" /home/yangmeixin/asiaticum/fa_pangenome_246_ph1_group_55/asiaticum_db/proteins/proteins_{0}.fasta > /home/yangmeixin/asiaticum/secretory_protein_prediction/renamed_proteins/proteins_{0}_renamed.fasta'.format(strain_num)
    check = subprocess.check_call(cmd, shell=True)
    if check == 0:
        print(str(strain_num) + ' renamed successfully')
    else:
        print(str(strain_num) + ' renamed failed')

def secretomep_predict(strain_num):
    cmd_1 = 'secretomep -v -s /home/yangmeixin/asiaticum/secretory_protein_prediction/renamed_proteins/proteins_{0}_renamed.fasta > /home/yangmeixin/asiaticum/secretory_protein_prediction/secretomep_results/{0}_secretomep_result.txt'.format(strain_num)
    check_1 = subprocess.check_call(cmd_1, shell=True)
    if check_1 == 0:
        print(str(strain_num) + ' run secretomep successfully')
    else:
        print(str(strain_num) + ' run secretomep failed')


if __name__ == '__main__':
    pool = Pool(41)
    getted_strain_list = get_strain_list()
    pool.map(replace_protein_name, getted_strain_list)
    pool.map(secretomep_predict, getted_strain_list)

# command line: ./non_classical_secretory_protein_prediction.py

