import assert from "node:assert/strict";
import test from "node:test";
import { allowedStatuses, validateRepair } from "../static/repairs.mjs";

const valid = {
  rider_label: "Rider 014",
  bicycle_type: "city",
  repair_description: "Brake adjustment",
  preferred_day: "",
};

test("accepts optional day and server-matching boundaries", () => {
  assert.equal(validateRepair(valid), null);
  assert.equal(validateRepair({ ...valid, repair_description: "x" }), null);
  assert.equal(validateRepair({
    ...valid, repair_description: "🚲".repeat(240), preferred_day: "d".repeat(40),
  }), null);
});

test("rejects missing or invalid input", () => {
  for (const [field, value] of [
    ["rider_label", " "], ["bicycle_type", "mountain"], ["repair_description", " "],
    ["repair_description", "x".repeat(241)], ["preferred_day", "d".repeat(41)],
  ]) {
    assert.equal(validateRepair({ ...valid, [field]: value })[0], field);
  }
});

test("offers only allowed changes and none from terminal statuses", () => {
  assert.deepEqual(allowedStatuses["Pending review"], ["Accepted", "Declined"]);
  assert.deepEqual(allowedStatuses.Accepted, ["Completed"]);
  assert.deepEqual(allowedStatuses.Completed, []);
  assert.deepEqual(allowedStatuses.Declined, []);
});
