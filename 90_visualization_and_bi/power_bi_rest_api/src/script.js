const API_BASE_URL = "http://127.0.0.1:5000";

const models = window["powerbi-client"].models;
const reportContainer = document.getElementById("reportContainer");
const roleDropdown = document.getElementById("roleDropdown");
const userDropdown = document.getElementById("userDropdown");
const statusBadge = document.getElementById("statusBadge");

// Parsed rows from users.csv, kept for building the dependent dropdowns.
let csvData = [];

/**
 * 1. Load CSV File just to get the list of usernames for the dropdown
 */
function loadUserList() {
  Papa.parse("users.csv", {
    download: true,
    header: true,
    skipEmptyLines: true,
    complete: function (results) {
      csvData = results.data;
      populateRoleDropdown();
    },
    error: function (err) {
      console.error("Error loading CSV:", err);
      statusBadge.innerText = "Error: CSV Not Found";
    },
  });
}

/**
 * 2a. Fill the RLS level (role) dropdown from the users.csv column headers.
 */
function populateRoleDropdown() {
  const roles = new Set();

  csvData.forEach((row) => {
    Object.keys(row).forEach((column) => {
      const role = (column || "").replace(/^\uFEFF/, "").trim();
      if (role) {
        roles.add(role);
      }
    });
  });

  Array.from(roles)
    .sort()
    .forEach((role) => {
      const option = document.createElement("option");
      option.value = role;
      option.text = role;
      roleDropdown.add(option);
    });

  populateUserDropdown();
}

/**
 * 2b. Fill the user dropdown with the unique values of the selected RLS level.
 */
function populateUserDropdown() {
  const role = roleDropdown.value;
  const users = new Set();

  csvData.forEach((row) => {
    const value = (row[role] || "").trim();
    if (value) {
      users.add(value);
    }
  });

  // Keep only the placeholder option, then add the users of this role.
  userDropdown.innerHTML = '<option value="">-- Select a User --</option>';

  Array.from(users)
    .sort()
    .forEach((user) => {
      const option = document.createElement("option");
      option.value = user;
      option.text = user;
      userDropdown.add(option);
    });
}

/**
 * 3. MAIN FUNCTION: Fetch live token from Flask and Embed
 */

const STATUS_STYLES = {
  loading: { text: "Requesting Secure Token...", bg: "#fff3cd" },
  active: { text: "Live Session Active", bg: "#d4edda" },
  error: { text: "Embed Error", bg: "#f8d7da" },
  denied: { text: "Access Denied", bg: "#f8d7da" },
};

function setStatus(state, customText = null) {
  const { text, bg } = STATUS_STYLES[state];
  statusBadge.textContent = customText ?? text;
  statusBadge.style.background = bg;
}

async function fetchEmbedConfig(email, rlsRole) {
  const response = await fetch(`${API_BASE_URL}/get-embed-config`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ email, rls_role: rlsRole }),
  });

  const data = await response.json().catch(() => ({}));

  if (!response.ok || data.error) {
    throw new Error(
      data.details || data.error || `HTTP ${response.status}: Failed to fetch embed config`,
    );
  }

  return data;
}

async function embedReport(userEmail, role) {
  setStatus("loading");

  try {
    const { embed_token, embed_url, report_id } = await fetchEmbedConfig(userEmail, role);

    const config = {
      type: "report",
      tokenType: models.TokenType.Embed,
      accessToken: embed_token,
      embedUrl: embed_url,
      id: report_id,
      settings: {
        panes: {
          filters: { visible: false },
          pageNavigation: { visible: true },
        },
      },
    };

    powerbi.reset(reportContainer);
    const report = powerbi.embed(reportContainer, config);

    report.on("loaded", () => setStatus("active"));

    report.on("error", (event) => {
      console.error("Power BI SDK Error:", event.detail);
      setStatus("error", `Embed Error: ${event.detail?.message || "Render failed"}`);
    });

    return report;
  } catch (err) {
    console.error("Embedding failed:", err);
    setStatus("denied", `Access Denied: ${err.message}`);
    return null;
  }
}

/**
 * 4. Event Listeners
 */
roleDropdown.addEventListener("change", () => {
  populateUserDropdown();
  userDropdown.selectedIndex = 0;
});

userDropdown.addEventListener("change", (e) => {
  if (e.target.value) {
    embedReport(e.target.value, roleDropdown.value);
  }
});

// Start the app
loadUserList();
