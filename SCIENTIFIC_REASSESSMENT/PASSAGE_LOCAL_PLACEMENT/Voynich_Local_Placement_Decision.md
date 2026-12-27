# Local placement and coordinated variation

**21 December 2026 · Complete for review · Separate follow-up to The Missing Fourth**

## Decision

Keep three results separate. Some one-character alternatives strongly favour a line edge. Nearby visible endings improve conditional predictions of a single missing ending. The wider evidence gives little support for a general rule that a recurring passage preserves its total number of letters. The concentration of specific comparisons on f108 warrants retention with the opportunity and overlap checks.

An insertion, deletion or substitution describes the relationship between two recorded strings. Either could have been written first. Transcription characters, groups and measured ink spans are different units. No reading, historical intention, copying direction or meaning has been assigned.

## 1 · What position predicts

The 31,830 eligible main groups come from 3,986 lines on 204 page identifiers. We compared one-edit alternatives on the same face in the same assigned hand. We counted how often the specified alternative occupies an edge while the other occupies an interior position. One occurrence may enter multiple comparisons. A separate greedy check prevents reuse within each contrast.

| Alternative at the specified edge | All main comparisons | Without reuse | Reserved sheets |
|---|---:|---:|---:|
| Longer form at line start | 5,442/7,547 | 1,163/1,599 | 1,732/2,239 |
| Leading d at line start | 1,051/1,088 | 270/292 | 300/309 |
| Single d before y at line start | 314/733 | 81/168 | 71/126 |
| Single d before y at line end | 307/611 | 115/185 | 91/125 |
| Final m versus r at line end | 340/347 | 134/140 | 87/91 |
| Final m versus l at line end | 289/309 | 116/128 | 69/79 |

Leading d is favoured on 45 of 46 informative sheets. The final m versus r contrast favours m on 29 of 29. The three most frequent leading-d alternatives do not account for the whole effect. After their removal 408/444 favour leading d. At a restart after a marked drawing interruption, the longer form wins 280/558. Directly comparing line starts and restarts yields only 98 informative comparisons, 60 favouring the true start. This evidence does not isolate the effect of an illustration.

## 2 · The prediction test

We set aside 16 complete sheets before these fits, including all their faces and leaves. The remaining 34 include f108, f103 and M-1. Earlier studies had already surveyed the entire manuscript. The endpoint is the probability of one d immediately before final y. Both versions of each candidate had to occur in the development data. Of 4,438 eligible-shape y endings in the reserved set, 2,948 passed this filter. There were 6,616 training examples.

| Features | Mean log loss in nats, lower is better |
|---|---:|
| Short partner, hand, quire and partner interactions | 0.54101 |
| Add line and fragment positions and lengths | 0.54833 |
| Add masked neighbours to the baseline | 0.53847 |
| Add both position and masked neighbours to the baseline | 0.54074 |
| Use position and intact neighbours with the baseline | 0.52390 |

The primary model improved over the baseline on 8/16 sheets. Its gain of 0.00027 has a paired 95% sheet bootstrap interval from −0.01240 to +0.00820. Position and masked neighbours do not provide a reliable improvement here. The full-neighbour model improves on the masked one on 15/16 sheets, but its direct advantage over baseline has an interval including zero.

A secondary analysis designed after the scores were seen uses other visible groups. Given the masked model, rates on other lines of this face and more distant groups in this fragment, the loss is 0.50701. Adding immediate neighbours’ ending states reduces it to 0.49804. The paired gain of 0.00897 has an interval from 0.00450 to 0.01274 and improves 14/16 sheets. The direction persists outside quires M and T and in the three alternate readings. These are conditional predictions with local context visible, on the same reserved subset. No target supplies its own ending to its features.

## 3 · Local agreement and its limits

An independent descriptive count admits partners attested both ways anywhere in the reading. Of 3,473 eligible adjacent pairs, 894 omit d twice and 1,319 contain it twice. The resulting 2,213 agreements compare with 2,074.97 expected after redistributing forms by short partner on the same face and hand. With exchanges confined to fragments the expectation rises to 2,204.67.

A further control holds each line’s d total and each short partner’s d count on the face. It gives a mean of 2,190.78 agreements and 22/999 draws at least as high as observed. Only about 451 of 10,034 positions change per draw. The corresponding reserved count is 666 against 662.63. Outside M and T the count is 691 against 691.29. This control fixes information that was unavailable to the predictor. It limits the case for an independent agreement rule.

The earlier broad count of 307 qualifying adjacent sets still lies below every fresh page shuffle, with a median of 362. Exact distance from the start or end of a fragment gives medians 333 and 332. Matching both adjacent forms after d removal produces 307 but changes only 12 slots at the median. A control with matched movement also gives 307. Roughly 41 of the 55 missing sets involve at least one d insertion away from final y. The earlier result cannot be attributed solely to the final-y contrast.

## 4 · Passage-wide properties

Under comparison after removing d separately from each group, 278 pairs of three-group windows match in main. Of these, 106 are exact repeats. Among 172 with different d allocations, 64 differ at two or more positions and 17 preserve the d total. This is 9.88% against medians of 13.66% in compatible page shuffles and 12.44% in fixed-length adjacent-pair reconstructions. Seven survive removing f75, f84, f103 and f108. The direction relative to the fixed control varies by reading. Preserving the d total automatically preserves unspaced character length in this search.

The independent one-edit search with any character finds 2,519 triple comparisons on different lines with one exact group and two edited groups. Among 805 with two indels, 392 preserve length and 66 preserve the full character inventory. Nineteen of those 66 simply exchange whole groups. The 47 remaining compare with a fixed-pair median of 48. Among 498 double substitutions, 21 invert the same substitution, against 18 typical under the fixed control. Substitution alone retains length automatically. The other 1,216 comparisons have one indel and one substitution.

## 5 · The photographs

For f108v.38 and .52 the last two groups have 11 characters apiece. Counting five subsequent groups on each row leaves 935 versus 799 pixels to the row end. Both passages have the same position measured in groups but different horizontal positions.

| Extent ending at the same point in each passage | v.38 | v.52 | Second minus first over 81 paired settings |
|---|---:|---:|---:|
| Two groups | 280 px | 271 px | −12 to −7 px |
| Three groups | 481 px | 480 px | −4 to +1 px |
| Four groups | 670 px | 712 px | +39 to +43 px |

When half of each outer gap is included, the two-group spans become 313.5 and 314.5 pixels. The triples become 512 and 524.5. No stable equality follows from expanding the interval or changing the boundary convention. The two original Yale TIFFs and all 17 overlapping strips were checked. The earlier coordinate file does not reproduce native spans consistently and was used only for sensitivity. No drawing crosses these focal rows.

## Bonus Round · The two comparisons that meet on f108v.52

Among the 66 comparisons that exchange one copy of the same character, just five occur between different lines on the same face. All five are on f108 in every reading. In main they are r.6 with r.42, r.45 with r.37, v.35 with v.46, v.33 with v.52, and v.38 with v.52. All five differ even after removing the spaces. Only four can be selected without reusing groups.

| Site | Sequence | Relationship |
|---|---|---|
| f108v.33, groups 8–10 | `qokedy qokeedy cheedy` | e comparison with v.52 groups 3–5 |
| f108v.52, groups 3–6 | `qokeedy qokeedy chedy qokeey` | Two overlapping triples |
| f108v.38, groups 3–5 | `qokeedy chey qokeedy` | d comparison with v.52 groups 4–6 |

The same `chedy` at v.52 group 5 differs from `cheedy` in one and `chey` in the other. The first v.52 triple occurs exactly twice in all four readings, here and on f84r.22 groups 7–9, linking back to M-1. The shared groups prevent treating the observations as independent.

With fixed local pairs and lengths the two named three-group continuations are forced at the observed distance on f108v. Requiring the identical doubled prefix gives an exact fraction of 1/6 in main and RF and 1/12 in IT and split ZL, ignoring original row identity. The main four-group pair is the only balanced d example shared by all four readings. Split ZL adds another.

In 999 fixed-length reconstructions, 218 produced at least five same-face triple comparisons on one leaf. Only two also had none on any other leaf. A fresh run gave 9/2,999 for that conjunction, versus 49/2,999 with variable lengths. The overlap involving two different letters at a common group occurred in 672/2,999 fixed draws. The confinement is more unusual than the overlap. We chose these conditions after inspecting the data. These are descriptive frequencies, with no search correction or independent replication.

## Disposition

Retain the location and uncertainty of the f108 examples. Future tests should separate the frequency of the underlying pairs from how variation clusters locally, and use independent data for confirmation. No change to Senior v9.2 or the transcription. Study 17, the separate olchedy census, wider spacing design, Option A and Experiment 01 remain on hold. Physical Boundary remains closed. The four deliverables are separate pending GitHub consolidation.
