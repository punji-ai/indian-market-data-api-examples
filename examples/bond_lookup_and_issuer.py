"""Resolve a bond or issuer name to its slug, then pull bond detail and
issuer-level aggregates (mutual fund exposure, named bank facility
exposure). Mirrors the Bonds/Bond issuers sections in
https://punji.ai/llms-api.md.

Note: a bond's slug ends in its ISIN ({issuer-slug}-{coupon}-{maturity}-
{isin}) - it is not a raw ISIN. Always resolve/search first rather than
constructing one.
"""
from _client import get


def resolve_bond(query: str) -> str | None:
    result = get("/bonds/resolve", {"q": query})
    if result["status"] == "resolved":
        return result["candidates"][0]["slug"]
    if result["status"] == "ambiguous":
        print(f"Ambiguous match for {query!r}:", result["candidates"])
        return None
    return None


def resolve_issuer(query: str) -> str | None:
    result = get("/bond-issuers/resolve", {"q": query})
    if result["status"] == "resolved":
        return result["candidates"][0]["slug"]
    if result["status"] == "ambiguous":
        print(f"Ambiguous match for {query!r}:", result["candidates"])
        return None
    return None


def bond_detail(slug: str) -> dict:
    return get(f"/bonds/{slug}")


def issuer_mf_exposure(slug: str) -> dict:
    return get(f"/bond-issuers/{slug}/mf-exposure")


def issuer_lenders(slug: str) -> list[dict]:
    return get(f"/bond-issuers/{slug}/lenders")


if __name__ == "__main__":
    bond_slug = resolve_bond("rec limited 2027")
    if bond_slug:
        print(f"Resolved bond slug: {bond_slug}")
        print(bond_detail(bond_slug))

    issuer_slug = resolve_issuer("rec limited")
    if issuer_slug:
        print(f"Resolved issuer slug: {issuer_slug}")
        print("MF exposure:", issuer_mf_exposure(issuer_slug))
        print("Lenders:", issuer_lenders(issuer_slug))
