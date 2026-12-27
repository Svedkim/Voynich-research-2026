"""Reconcile saved VDI-1 summary tables only. No original coordinate ZIPs,
images, upstream programmes, integrity checks or model execution required.
Run python3 check_coordinates.py census.csv cross.csv replay.zip
"""
import csv
import sys
from io import StringIO
from pathlib import Path
from zipfile import ZipFile


def parse(raw):
    return list(csv.DictReader(StringIO(raw.decode("utf-8-sig"))))


def by(rows, key):
    result = {r[key]: r for r in rows}
    assert len(result) == len(rows) == 225
    return result


def counts(rows, names):
    rows = list(rows)
    return tuple(sum(int(row[name]) for row in rows) for name in names.split())


if not __debug__ or len(sys.argv) != 4:
    raise SystemExit(__doc__)
census, crosswalk, replay = map(Path, sys.argv[1:])
c = by(parse(census.read_bytes()), "ductus_page_id")
x = by(parse(crosswalk.read_bytes()), "ductus_id")
with ZipFile(replay) as z:
    def table(name):
        return parse(z.read("vdi1_audit/work/" + name + ".csv"))

    geom = by(table("coordinate_source_pages"), "page")
    neural = by(table("neural_line_pages"), "page_id")
    links = by(table("schema_geometry_replay_by_page"), "page_id")
    diag = table("schema_diagnostics")

assert c.keys() == x.keys() == geom.keys() == neural.keys() == links.keys()
for page, row in c.items():
    assert row["pixel_registration"] == x[page]["pixel_registration"] == "unverified"
    assert row["line_records"] == geom[page]["equal_line_boxes"] == geom[page]["positive_preclip_bounds"]
    assert row["word_records"] == geom[page]["projected_retained_words"]
    assert geom[page]["exact_ordered_word_ids_and_labels"] == "True"
    assert row["neural_placements"] == links[page]["neural_first_word_match"]
    assert row["neural_placements"] == neural[page]["placement_scale_exactly_reproduced"]
    assert row["geometric_glyphs"] == links[page]["glyphs_neighbour_crop_matches"]

fixed = [r for r in geom.values() if r["frame_test"] == "EXACT_ALL_LINE_BOXES"]
fitted = [r for r in geom.values() if r["frame_test"] == "FITTED_SIMILARITY_EXACT_LINE_BOXES"]
assert (len(fixed),len(fitted)) == (219,6)
cols = "equal_line_boxes preclip_equal_stored reversed zero js_boxes exported_words"
assert counts(fixed,cols) == (5670,574,566,13,37228,36943)
assert counts(fitted,cols) == (99,0,0,1,658,658)
assert counts(fitted,"hd_holdout_word_boxes_compared hd_holdout_word_boxes_exact") == (658,561)
assert max(int(r["hd_holdout_max_endpoint_error_px"]) for r in fitted) == 1
print("Lines, unchanged envelopes, reversed, flat, source words, exported words")
for rows in (fixed,fitted):
    print(len(rows), "pages", counts(rows,cols))
assert counts(fixed,"projected_rejected_width_only projected_rejected_height_only "
                    "projected_rejected_both rejected_wholly_outside_or_at_viewport_edge") == (276,7,2,285)

simple = {k:r["guide_canvas_ids"] for k,r in x.items() if r["simple_reference_candidate"]=="yes"}
lookup = {k:r["pinned_iiif_label_match"] for k,r in geom.items() if r["pinned_iiif_label_match"]!="NO_EXACT_MATCH"}
assert simple == lookup and len(simple) == 176
assert len({c[k]["physical_sheet"] for k in simple}) == 50
assert len({i for ids in x.values() for i in ids["guide_canvas_ids"].split("|")}) == 202
for keys in (list(c), list(simple)):
    rows = [c[k] for k in keys]
    bad = [int(r["reversed_y_line_boxes"])+int(r["flat_y_line_boxes"]) for r in rows]
    print(len(keys),"pages, nonpositive lines, lines, affected pages:",
          sum(bad), counts(rows,"line_records")[0], sum(n>0 for n in bad))
    assert sum(bad) == (580 if len(keys)==225 else 133)
assert counts(c.values(),"word_records geometric_glyphs neural_placements geometric_strokes "
                         "glyph_boxes_out_of_frame neural_word_id_dangling_nonnull") == (37601,171005,133059,239828,4,0)
for mode in ("level_a_reassigned","level_a_registered","level_b_viterbi"):
    r, = [d for d in diag if d["stage"]==mode and d["metric"]=="glyph_px_any_dimension_vs_bbox"]
    print(mode, "stale/total", r["flagged"], r["eligible"])
assert counts(c.values(),"glyph_pixel_dimensions_disagree_with_box "
                         "glyph_mm_dimensions_disagree_at_native_scale") == (15115,0)

assert counts(neural.values(),"lines_dropped_by_height_width_or_missing_bbox height_width_eligible_lines "
    "lines_dropped_by_overlap fallback_called inference_candidate_crops inference_crops_with_a_placement "
    "placement_index_out_of_range") == (1426,4343,9,0,4334,4313,0)
hosts = counts(links.values(),"neural_null_expected neural_single_candidate neural_multi_candidate")
assert hosts == (4717,111988,16354)
print("0, 1, several eligible words",hosts)
assert counts(neural.values(),"linked_placements naive_disagree retained_line_parent_agree "
                             "retained_line_parent_disagree") == (128342,78548,115844,12498)
print("Linked placements, direct and corrected crop-parent disagreements",128342,78548,12498)
