#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""

import json

# 1. Nested lists as a tree
T = int | list["T"]

def count_tree(t: T) -> int:
    if not isinstance(t, list):
        return 1
    # return sum(count_tree(v) for v in t)
    count = 0
    for v in t:
        count += count_tree(v)
    return count

# 2. Nested dictionaries as a tree (web site pages)
site = {"title": "Home", "children": [
    {"title": "News", "children": [
        {"title": "2026"},
        {"title": "Archive"},
    ]},
    {"title": "About", "content": "Best news website"},
]}

def count_pages(node: dict) -> int:
    count = 1  # the page itself
    for child in node.get("children", []):
        count += count_pages(child)
    return count

# 3. JSON-like nested dictionaries (schema.org vocabulary)
org = {
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "Acme",
    "address": {
        "@type": "PostalAddress",
        "addressLocality": "Modena",
        "addressCountry": "IT",
    },
    "founder": {"@type": "Person", "name": "Ann Lee"},
    "subOrganization": [
        {"@type": "Organization", "name": "Research",
         "subOrganization": [
             {"@type": "Organization", "name": "AI Lab"},
         ]},
        {"@type": "Organization", "name": "Sales"},
    ],
}

def count_orgs(node: dict) -> int:
    count = 1  # the organization itself
    # a leaf has no "subOrganization" key: the loop does nothing (base case)
    for sub in node.get("subOrganization", []):
        count += count_orgs(sub)
    return count

# 4. Company organigram (nested dictionaries with salaries)
organigram = {"name": "Ann", "salary": 90, "reports": [
    {"name": "Bart", "salary": 60, "reports": [
        {"name": "Carol", "salary": 40, "reports": []},
        {"name": "Dave", "salary": 50, "reports": []},
    ]},
    {"name": "Bea", "salary": 50, "reports": []},
    {"name": "Bill", "salary": 60, "reports": [
        {"name": "Art", "salary": 30, "reports": []},
    ]},
]}

def main():
    tree = [[1, 2, [3, 4], [5]], 6]
    print("count_tree:", count_tree(tree))               # 6

    print("count_pages:", count_pages(site))             # 5
    print("count_pages(News):", count_pages(site["children"][0]))  # 3

    print(org["address"]["addressLocality"])             # Modena
    print(org["subOrganization"][0]["name"])             # Research
    print("count_orgs:", count_orgs(org))                # 4

    text = json.dumps(org, indent=2)
    copy = json.loads(text)
    print("json round-trip:", copy == org, count_orgs(copy))

if __name__ == "__main__":
    main()
