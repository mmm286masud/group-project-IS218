export const allowedStatuses = {
  "Pending review": ["Accepted", "Declined"],
  Accepted: ["Completed"],
  Declined: [],
  Completed: [],
};

export function validateRepair(repair) {
  if (!repair.rider_label.trim()) return ["rider_label", "Enter a fictional rider label."];
  if (!["city", "road", "other"].includes(repair.bicycle_type)) {
    return ["bicycle_type", "Choose a bicycle type."];
  }
  if (!repair.repair_description.trim() || [...repair.repair_description].length > 240) {
    return ["repair_description", "Enter a repair description of 1–240 characters."];
  }
  if ([...repair.preferred_day].length > 40) {
    return ["preferred_day", "Enter a preferred day of 40 characters or fewer."];
  }
  return null;
}

async function repairApi(path = "", method = "GET", data) {
  const response = await fetch("/api/repairs" + path, {
    method,
    headers: data ? { "Content-Type": "application/json" } : {},
    body: data ? JSON.stringify(data) : undefined,
    cache: "no-store",
  });
  const result = await response.json().catch(() => null);
  if (!response.ok || !result) {
    throw new Error(result?.error || "The shop record could not be loaded or saved. Try again.");
  }
  return result;
}

function feedback(message = "") {
  const element = document.querySelector("#feedback");
  element.hidden = !message;
  element.textContent = message;
}

function connectIntake() {
  const form = document.querySelector("#intake");
  const button = form.querySelector("button");
  button.disabled = false;
  form.addEventListener("input", (event) => {
    event.target.removeAttribute("aria-invalid");
    event.target.removeAttribute("aria-errormessage");
  });
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    feedback();
    const repair = Object.fromEntries(new FormData(form));
    const error = validateRepair(repair);
    if (error) {
      const [field, message] = error;
      const input = form.elements.namedItem(field);
      input.setAttribute("aria-invalid", "true");
      input.setAttribute("aria-errormessage", "feedback");
      feedback(message);
      input.focus();
      return;
    }
    button.disabled = true;
    try {
      const saved = await repairApi("", "POST", repair);
      window.location.assign("/repairs/" + saved.id);
    } catch (error) {
      feedback(error.message);
      button.disabled = false;
    }
  });
}

async function loadQueue() {
  const progress = document.querySelector("#progress");
  const list = document.querySelector("#queue");
  const repairs = await repairApi();
  for (const repair of repairs) {
    const row = document.createElement("li");
    const link = document.createElement("a");
    link.href = "/repairs/" + repair.id;
    link.textContent = `#${repair.id} · ${repair.rider_label}`;
    const summary = document.createElement("p");
    summary.textContent = `${repair.bicycle_type} bike · ${repair.repair_description}`;
    const info = document.createElement("div");
    info.append(link, summary);
    const status = document.createElement("span");
    status.className = "repair-status";
    status.textContent = repair.status;
    row.append(info, status);
    list.append(row);
  }
  progress.textContent = repairs.length ? "" : "No repair inquiries yet.";
}

const nextSteps = {
  "Pending review": "Review the inquiry and choose whether the shop can take the job.",
  Accepted: "Mark the inquiry Completed once the repair is finished. Confirm timing separately.",
  Declined: "This inquiry is closed.",
  Completed: "This repair is complete.",
};

async function connectReceipt(id) {
  const progress = document.querySelector("#progress");
  const details = document.querySelector("#details");
  const form = document.querySelector("#status-form");
  const select = form.querySelector("select");
  const button = form.querySelector("button");
  const path = "/" + id;

  function render(repair) {
    const fields = [
      ["Rider label", repair.rider_label],
      ["Bicycle type", repair.bicycle_type],
      ["Description", repair.repair_description],
      ["Preferred day (request only)", repair.preferred_day || "None provided"],
      ["Current status", repair.status],
    ];
    details.replaceChildren();
    for (const [label, value] of fields) {
      const term = document.createElement("dt");
      const description = document.createElement("dd");
      term.textContent = label;
      description.textContent = value;
      details.append(term, description);
    }
    document.querySelector("#next").textContent = nextSteps[repair.status] || "";
    const options = allowedStatuses[repair.status] || [];
    select.replaceChildren(new Option("Choose a status", ""), ...options.map((status) => new Option(status)));
    form.hidden = options.length === 0;
    document.querySelector("#receipt").hidden = false;
  }

  render(await repairApi(path));
  progress.textContent = "";
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    feedback();
    button.disabled = true;
    try {
      const saved = await repairApi(path + "/status", "PATCH", { status: select.value });
      render(saved);
      progress.textContent = "Status saved: " + saved.status;
      if (form.hidden) {
        document.querySelector("h1").setAttribute("tabindex", "-1");
        document.querySelector("h1").focus();
      } else {
        select.focus();
      }
    } catch (error) {
      feedback(error.message);
      try {
        render(await repairApi(path));
      } catch {
        // Keep the current details visible if the refresh fails.
      }
    } finally {
      button.disabled = false;
    }
  });
}

if (typeof document !== "undefined") {
  const page = document.querySelector("main").dataset;
  if (page.page === "intake") connectIntake();
  const loading = ["queue", "intake"].includes(page.page) ? loadQueue() :
    page.page === "receipt" ? connectReceipt(page.repairId) : null;
  loading?.catch((error) => {
    document.querySelector("#progress").textContent = "";
    feedback(error.message);
  });
}
