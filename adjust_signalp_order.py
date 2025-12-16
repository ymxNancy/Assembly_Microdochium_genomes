#!/usr/bin/env python3
# -*- coding: utf-8 -*-

def change_signalp_order():
    for i in range(1,247):
        new_signalp_file = '/home/yangmeixin/asiaticum/secretory_protein_prediction/reordered_signalp_results/' + str(i) + '_signalp_prediction_results.txt'
        with open('/home/yangmeixin/asiaticum/secretory_protein_prediction/signalp_results/' + str(i) + '/prediction_results.txt', 'r') as f1, open(new_signalp_file, 'w') as f2:
            n = 0
            for line in f1:
                line = line.strip()
                if line.startswith('# SignalP'):
                    f2.write(line + '\n')
                elif line.startswith('# ID'):
                    f2.write('# ID\tPrediction\tSP(Sec/SPI)\tOTHER\tCS Position\n')
                else:
                    line = line.split('\t')
                    if len(line) == 4:
                        #print(line)
                        new_line = line[0] + '\t' + line[1] + '\t' + line[3] + '\t' + line[2] + '\t'
                        f2.write(new_line + '\n')
                    elif len(line) == 5:
                        #print(line)
                        new_line = line[0] + '\t' + line[1] + '\t' + line[3] + '\t' + line[2] + '\t' + line[4]
                        f2.write(new_line + '\n')

if __name__ == '__main__':
    ordered = change_signalp_order()



