// Configuration: Point this to your Flask Server
const API_URL = "http://127.0.0.1:5000/get-embed-config";

const models = window['powerbi-client'].models;
const reportContainer = document.getElementById('reportContainer');
const userDropdown = document.getElementById('userDropdown');
const statusBadge = document.getElementById('statusBadge');

/**
 * 1. Load CSV File just to get the list of usernames for the dropdown
 */
function loadUserList() {
    Papa.parse("users.csv", {
        download: true,
        header: true,
        skipEmptyLines: true,
        complete: function(results) {
            populateDropdown(results.data);
        },
        error: function(err) {
            console.error("Error loading CSV:", err);
            statusBadge.innerText = "Error: CSV Not Found";
        }
    });
}

/**
 * 2. Fill the dropdown menu
 */
function populateDropdown(data) {
    data.forEach(user => {
        if(user.UserEmail) {
            let option = document.createElement("option");
            option.value = user.UserEmail;
            option.text = user.UserEmail;
            userDropdown.add(option);
        }
    });
}

/**
 * 3. MAIN FUNCTION: Fetch live token from Flask and Embed
 */
async function embedReport(userEmail) {
    statusBadge.innerText = "Requesting Secure Token...";
    statusBadge.style.background = "#fff3cd"; // Warning/Loading color

    try {
        // Call your Python Flask API
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email: userEmail })
        });

        const configData = await response.json();

        if (!response.ok || configData.error) {
            throw new Error(configData.details || configData.error || "Failed to get config");
        }

        // Configuration for the Power BI Client
        const config = {
            type: 'report',
            tokenType: models.TokenType.Embed,
            accessToken: configData.embed_token,
            embedUrl: configData.embed_url,
            id: configData.report_id, 
            settings: {
                panes: {
                    filters: { visible: false },
                    pageNavigation: { visible: true }
                }
            }
        };

        // Reset and Embed
        powerbi.reset(reportContainer);
        const report = powerbi.embed(reportContainer, config);

        statusBadge.innerText = "Live Session Active";
        statusBadge.style.background = "#d4edda"; // Success color

        report.on("error", function (event) {
            console.error(event.detail);
            statusBadge.innerText = "Embed Error";
        });

    } catch (err) {
        console.error("Embedding failed:", err);
        statusBadge.innerText = "Access Denied";
        statusBadge.style.background = "#f8d7da"; // Error color
        alert("Error: " + err.message);
    }
}

/**
 * 4. Event Listener
 */
userDropdown.addEventListener('change', (e) => {
    if (e.target.value) {
        embedReport(e.target.value);
    }
});

// Start the app
loadUserList();