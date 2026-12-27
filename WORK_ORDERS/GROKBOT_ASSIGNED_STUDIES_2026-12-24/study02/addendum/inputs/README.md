# Comparison inputs for Studies 2 and 4

[Study 2](../../RESULTS_README.md) · [Study 4](../../../study04/RESULTS_README.md) · [Recorded transformations](../STUDY_02_ADDENDUM_v2_2026-12-24.md)

## Goethe’s Faust

The German play used in the analysis came from [Project Gutenberg eBook 2229](https://www.gutenberg.org/ebooks/2229), by Johann Wolfgang von Goethe. The public edition omits the trimmed text. The historical manifests keep its expected digest. Check the [source conditions](https://www.gutenberg.org/policy/license.html) before obtaining or redistributing an edition.

Obtain the plain UTF-8 text locally. Run the following from this folder, writing to your own workspace.

```sh
python3 restore_faust.py /path/to/pg2229.txt /path/to/faust_pg2229_play_text_trimmed.txt
```

The [preparation script](restore_faust.py) follows the archived [Study 2 loader](../scripts_v4/s2_comparators_f1.py). It selects the second heading for the dedication through the final verse. It writes only a byte-identical result and refuses to overwrite an existing file. For Study 4 point the local copy of the loader at the prepared file. Original workspace paths in the archived code remain historical.

| File | SHA-256 |
| --- | --- |
| Original pg2229.txt | `fed2a58edd6910ee96d27ada614d34bcc41f03750d86541c41246bb74c564ff7` |
| Trimmed play | `af91be4628552774f97fa707807c6d1b78c5986c4a4daa9a85ff73f66abcece0` |

## Medieval Latin

[CREMMA Medii Aevi](https://github.com/HTR-United/CREMMA-Medieval-LAT/tree/292525969ad98380b398e6606a9c2a36d51913ae) by Thibault Clérice, Alix Chagué, Malamatenia Vlachou-Efstathiou and contributors. See the [complete author list and licence](https://github.com/HTR-United/CREMMA-Medieval-LAT/blob/292525969ad98380b398e6606a9c2a36d51913ae/htr-united.yml). The source data are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The [character mapping](cremma_diplomatic_mapping_table.json) records the project’s classification of characters and how they were transformed. The study normalised selected letters and mapped abbreviation signs to a shared symbol. The source page transcriptions are available upstream. The original ZIP digest was `4ddc8c18449af77b589388f31081f2d770b00ec2cb7d14dec3132c1a4f7879c5`.

## Manuscript readings

The RF files and the corpus pack retain their source headings. Credit the named transcribers and René Zandbergen. See the [transcription tables](https://www.voynich.nu/transcr.html) and [reuse notes](https://www.voynich.nu/roadmap.html). The CC0 dedication for the readings does not extend to the embedded format specification.
