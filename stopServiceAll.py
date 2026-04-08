import glob

output_file = '03_ALL_STP.txt' # SIMPEN DI FILE INI

with open(output_file, 'w', encoding='utf-8') as out:
    for filename in glob.glob('DMPX/*FILE_CONF_UPCC*'):
        with open(filename, encoding='utf-8') as f:
            for line in f:
                stripped = line.strip()
                if not stripped:
                    continue

                if any(z in line for z in ['_ZONE1_STP', '_ZONE2_STP', '_ZONE3_STP', '_ZONE4_STP', '_OUTER_STP']):
                    out.write(line)
                    
                    # Langsung tambahkan baris kosong jika memenuhi kondisi
                    if '_OUTER_STP' in line and 'POLICYRULE:POLICYNAME' in line:
                        out.write('\n')

print(f"Selesai! Hasil ada di {output_file}")
