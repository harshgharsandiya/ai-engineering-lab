# Experiment: <name>

**Date:** 2026-12-01 | **Roadmap topic:** RAG > Chunking | **Time spent:** 3h

## Goal

One sentence: what question am I trying to answer?

## Setup

Model, library versions, dataset, key parameters.

## What I did

3-5 bullets, no essays.

## Results

| Variant   | Metric | Score | Notes               |
| --------- | ------ | ----- | ------------------- |
| chunk 200 | hit@3  | 0.62  | misses long answers |
| chunk 800 | hit@3  | 0.71  | better, slower      |

## What failed / surprised me

- Overlap of 0 split a sentence in half, so retrieval missed the answer.
- Embedding model X was worse than expected on code.

## What I learned (layer 1)

Two or three sentences in my own words.

## Open questions / next

- Try reranking → added to PARKING_LOT.md

## How to run

`python main.py`
