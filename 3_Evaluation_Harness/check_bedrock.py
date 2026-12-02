# -*- coding: utf-8 -*-
"""Diagnostics: what Bedrock models/profiles are reachable, and do the configured
judge + embedding models actually respond? Run this before the full pipeline."""
import boto3
import config as C


def list_profiles():
    br = boto3.client('bedrock', region_name=C.AWS_REGION)
    print(f'\n=== Inference profiles in {C.AWS_REGION} (Claude/Titan) ===')
    try:
        profs = br.list_inference_profiles().get('inferenceProfileSummaries', [])
        for p in profs:
            pid = p.get('inferenceProfileId', '')
            if any(k in pid.lower() for k in ['claude', 'titan', 'embed']):
                print(' ', pid)
    except Exception as e:
        print('  (could not list inference profiles:', e, ')')


def test_chat():
    print(f'\n=== Test judge LLM: {C.JUDGE_MODEL_ID} ===')
    llm = C.get_bedrock_chat()
    resp = llm.invoke('Reply with exactly: OK')
    print('  Response:', getattr(resp, 'content', resp))


def test_embed():
    print(f'\n=== Test embeddings: {C.EMBED_MODEL_ID} ===')
    emb = C.get_bedrock_embeddings()
    v = emb.embed_query('hello world')
    print(f'  Embedding dim: {len(v)}')


if __name__ == '__main__':
    print('Region:', C.AWS_REGION)
    list_profiles()
    try:
        test_chat()
    except Exception as e:
        print('  JUDGE FAILED:', type(e).__name__, str(e)[:300])
    try:
        test_embed()
    except Exception as e:
        print('  EMBED FAILED:', type(e).__name__, str(e)[:300])
