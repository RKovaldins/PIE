from __future__ import annotations

import hashlib
import json
import re
import shutil
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
PIE_ROOT = ROOT / "PIE_v1.0"
PACKET_INDEX = PIE_ROOT / "candidates" / "theory_import_packets_v0_12" / "THEORY_IMPORT_PACKET_INDEX_v0_12.json"
DERIVATION_SUMMARY = PIE_ROOT / "runs" / "epoch_5_theory_derivation_pipeline_v0_3" / "epoch_5_theory_derivation_pipeline_v0_3.json"
REPLAY_SUMMARY = PIE_ROOT / "runs" / "epoch_5_ancestral_replay_tests_v0_3" / "epoch_5_ancestral_replay_tests_v0_3.json"

OUT_DIR = PIE_ROOT / "runs" / "epoch_5_blinded_ancestral_identifiability_audit_v0_1"
SUMMARY_JSON = OUT_DIR / "epoch_5_blinded_ancestral_identifiability_audit_v0_1.json"
SUMMARY_MD = OUT_DIR / "EPOCH_5_BLINDED_ANCESTRAL_IDENTIFIABILITY_AUDIT_v0_1.md"
EPOCH_MIRROR = PIE_ROOT / "EPOCH 5" / "runs" / OUT_DIR.name

ROUTE_TOKENS = [
    "P_pack",
    "I_X",
    "T_cont",
    "J_carry",
    "partial_mu",
    "delta S",
    "delta^2 S",
    "Field",
]


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def write_json(path: Path, payload: dict[str, Any] | list[Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def normalize_token(token: str) -> str:
    return re.sub(r"[^A-Za-z0-9_]+", "", token)


def blind_descendant(derived_row: dict[str, Any]) -> dict[str, Any]:
    object_json = read_json(Path(derived_row["object_path"]))
    engine_json = read_json(Path(derived_row["engine_path"]))
    field_json = read_json(Path(derived_row["field_equation_path"]))

    engine_blob = " ".join(engine_json["engine_equations"])
    field_blob = " ".join(field_json["stationarity_equations"]) + " " + " ".join(field_json["component_family_equations"])
    route_slots = sorted(
        {
            normalize_token(token)
            for token in ROUTE_TOKENS
            if token in engine_blob or token in field_blob or token in field_json["action_equation"]
        }
    )
    stationarity_slots = sorted(
        {
            normalize_token(token)
            for token in ["delta S", "delta^2 S", "partial_mu", "delta Phi", "delta Pi"]
            if token in field_blob or token in field_json["action_equation"]
        }
    )

    return {
        "theory_id": derived_row["theory_id"],
        "beta_keys": sorted(object_json["beta_payload"].keys()),
        "route_slots": route_slots,
        "stationarity_slots": stationarity_slots,
        "component_family_count": len(field_json["component_family_equations"]),
        "observable_count": len(object_json["observable_payload"]["empirical_observables"]),
        "blinding_receipt": {
            "removed_fields": [
                "same_source_signature",
                "parent_object_equation",
                "ancestry_label",
                "generic_field_family_ref",
            ]
        },
    }


def recover_parent_blind(descendants: list[dict[str, Any]]) -> dict[str, Any]:
    beta_keys = sorted(set.intersection(*(set(row["beta_keys"]) for row in descendants)))
    route_slots = sorted(set.intersection(*(set(row["route_slots"]) for row in descendants)))
    stationarity_slots = sorted(set.intersection(*(set(row["stationarity_slots"]) for row in descendants)))
    component_floor = min(row["component_family_count"] for row in descendants)
    observable_floor = min(row["observable_count"] for row in descendants)
    payload = {
        "shared_branch_basis": beta_keys,
        "shared_route_slots": route_slots,
        "shared_stationarity_slots": stationarity_slots,
        "shared_component_floor": component_floor,
        "shared_observable_floor": observable_floor,
    }
    fingerprint = hashlib.sha256(json.dumps(payload, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()
    return {
        "payload": payload,
        "fingerprint": fingerprint,
    }


def partition_descendants(descendants: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    ordered = sorted(descendants, key=lambda row: row["theory_id"])
    part_a = ordered[::2]
    part_b = ordered[1::2]
    return part_a, part_b


def held_out_replay_ok(recovered_parent: dict[str, Any], held_out: list[dict[str, Any]]) -> tuple[bool, list[dict[str, Any]], bool]:
    payload = recovered_parent["payload"]
    shared_beta = set(payload["shared_branch_basis"])
    shared_route = sorted(payload["shared_route_slots"])
    shared_stationarity = sorted(payload["shared_stationarity_slots"])
    component_floor = payload["shared_component_floor"]
    observable_floor = payload["shared_observable_floor"]

    receipts: list[dict[str, Any]] = []
    branch_budget_ok = True
    all_ok = True
    for row in held_out:
        uses_only_branch_basis = shared_beta == set(row["beta_keys"])
        route_match = shared_route == sorted(row["route_slots"])
        stationarity_match = shared_stationarity == sorted(row["stationarity_slots"])
        component_match = row["component_family_count"] >= component_floor
        observable_match = row["observable_count"] >= observable_floor
        passed = uses_only_branch_basis and route_match and stationarity_match and component_match and observable_match
        receipts.append(
            {
                "theory_id": row["theory_id"],
                "uses_only_branch_basis": uses_only_branch_basis,
                "route_match": route_match,
                "stationarity_match": stationarity_match,
                "component_match": component_match,
                "observable_match": observable_match,
                "HeldOutReplayMemberOK": passed,
            }
        )
        branch_budget_ok = branch_budget_ok and uses_only_branch_basis
        all_ok = all_ok and passed
    return all_ok, receipts, branch_budget_ok


def delete_control_ok(recovered_parent: dict[str, Any], held_out: list[dict[str, Any]]) -> tuple[bool, list[dict[str, Any]]]:
    payload = recovered_parent["payload"]
    controls: list[dict[str, Any]] = []
    all_failures_detected = True

    for key in ["shared_route_slots", "shared_stationarity_slots", "shared_branch_basis"]:
        values = list(payload[key])
        if not values:
            continue
        victim = values[0]
        mutated = {
            "payload": {
                **payload,
                key: [item for item in values if item != victim],
            }
        }
        held_ok, _, _ = held_out_replay_ok(mutated, held_out)
        control_pass = not held_ok
        controls.append(
            {
                "delete_key": key,
                "deleted_value": victim,
                "held_out_replay_destroyed": control_pass,
            }
        )
        all_failures_detected = all_failures_detected and control_pass

    return all_failures_detected, controls


def render_summary_md(summary: dict[str, Any]) -> str:
    return "\n".join(
        [
            "# EPOCH_5_BLINDED_ANCESTRAL_IDENTIFIABILITY_AUDIT_v0_1",
            "",
            r"\[",
            r"\operatorname{AncestralIdentifiabilityOK}=([\widehat C_A]=[\widehat C_B])\land \operatorname{HeldOutReplayOK}\land \operatorname{BranchBudgetOK}\land \operatorname{ActualDeleteControlOK}",
            r"\]",
            "",
            f"- replay_pass_count: {summary['replay_pass_count']}",
            f"- held_out_replay_ok: {summary['HeldOutReplayOK']}",
            f"- branch_budget_ok: {summary['BranchBudgetOK']}",
            f"- actual_delete_control_ok: {summary['ActualDeleteControlOK']}",
            f"- ancestral_identifiability_ok: {summary['AncestralIdentifiabilityOK']}",
        ]
    )


def main() -> None:
    packet_index = read_json(PACKET_INDEX)
    derivation = read_json(DERIVATION_SUMMARY)
    replay = read_json(REPLAY_SUMMARY)
    _ = packet_index

    replay_pass_ids = {row["theory_id"] for row in replay["receipts"] if row["FieldRecoveryOK_k"]}
    derived_rows = [row for row in derivation["packets"] if row["theory_id"] in replay_pass_ids]
    descendants = [blind_descendant(row) for row in derived_rows]

    part_a, part_b = partition_descendants(descendants)
    recovered_a = recover_parent_blind(part_a)
    recovered_b = recover_parent_blind(part_b)

    held_out_ok, held_out_receipts, branch_budget_ok = held_out_replay_ok(recovered_a, part_b)
    delete_ok, delete_controls = delete_control_ok(recovered_a, part_b)

    ancestral_identifiability_ok = bool(
        recovered_a["fingerprint"] == recovered_b["fingerprint"]
        and held_out_ok
        and branch_budget_ok
        and delete_ok
    )

    summary = {
        "schema": "epoch_5_blinded_ancestral_identifiability_audit_v0_1",
        "replay_pass_count": len(descendants),
        "partition_sizes": {"A": len(part_a), "B": len(part_b)},
        "blinding_rule": {
            "removed_from_descendants_and_auditor": [
                "same_source_signature",
                "parent_object_equation",
                "expected_ancestry_label",
                "generic_field_family_ref",
            ]
        },
        "C_hat_A": recovered_a,
        "C_hat_B": recovered_b,
        "HeldOutReplayOK": held_out_ok,
        "held_out_receipts": held_out_receipts,
        "BranchBudgetOK": branch_budget_ok,
        "ActualDeleteControlOK": delete_ok,
        "delete_controls": delete_controls,
        "AncestralIdentifiabilityOK": ancestral_identifiability_ok,
        "verdict": (
            "BLINDED_ANCESTRAL_IDENTIFIABILITY_SEEDED"
            if ancestral_identifiability_ok
            else "BLINDED_ANCESTRAL_IDENTIFIABILITY_NOT_YET_SEEDED"
        ),
        "next_pressure": [
            "promote no-private-cheating and self-audit recovery together because the common leakage direction is now tested as one object"
            if ancestral_identifiability_ok
            else "repair held-out replay or delete-control failure before promoting identifiability",
        ],
    }

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    write_json(SUMMARY_JSON, summary)
    write_text(SUMMARY_MD, render_summary_md(summary))

    if EPOCH_MIRROR.exists():
        shutil.rmtree(EPOCH_MIRROR)
    shutil.copytree(OUT_DIR, EPOCH_MIRROR)


if __name__ == "__main__":
    main()



