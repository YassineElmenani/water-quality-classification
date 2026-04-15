document.addEventListener("DOMContentLoaded", () => {

const fields = [
  'ph', 'Hardness', 'Solids', 'Chloramines',
  'Sulfate', 'Conductivity', 'Organic_carbon',
  'Trihalomethanes', 'Turbidity'
];

const defaultValues = {
  "ph": 9.445130,
  "Hardness": 145.805402,
  "Solids": 13168.529156,
  "Chloramines": 9.444471,
  "Sulfate": 310.583374,
  "Conductivity": 592.659021,
  "Organic_carbon": 8.606397,
  "Trihalomethanes": 77.577460,
  "Turbidity": 3.875165
};

const parameterInfo = {
    ph: {
        title: "pH",
        description: "Indicates if the water is acidic or neutral (ideal is around 7)"
    },
    Hardness: {
        title: "Hardness",
        description: "Amount of minerals like calcium and magnesium"
    },
    Solids: {
        title: "Solids",
        description: "Total dissolved substances in the water"
    },
    Chloramines: {
        title: "Chloramines",
        description: "Chemicals used to disinfect water"
    },
    Sulfate: {
        title: "Sulfate",
        description: "Naturally occurring salts in water"
    },
    Conductivity: {
        title: "Conductivity",
        description: "Shows how much minerals are present (electric conductivity)"
    },
    Organic_carbon: {
        title: "Organic Carbon",
        description: "Organic matter that may indicate pollution"
    },
    Trihalomethanes: {
        title: "Trihalomethanes",
        description: "Chemical byproducts from water treatment"
    },
    Turbidity: {
        title: "Turbidity",
        description: "Measures how clear or cloudy the water is"
    }
};

// Info Card Functions
function showInfo(title, description, isError = false) {
    const infoContent = document.getElementById('infoContent');
    if (!infoContent) return;
    infoContent.innerHTML = `
        <h4 style="${isError ? 'color: #e74c3c;' : 'color: #667eea;'}">${title}</h4>
        <p>${description}</p>
    `;
}

function resetInfoCard() {
    const infoContent = document.getElementById('infoContent');
    if (!infoContent) return;
    infoContent.innerHTML = '<p class="info-placeholder">Click on any input field to see its explanation here</p>';
}

// Event Listeners for Focus
fields.forEach(f => {
    const input = document.getElementById(f);
    if (input) {
        input.addEventListener('focus', () => {
            showInfo(parameterInfo[f].title, parameterInfo[f].description);
            input.classList.remove('error');
            const errorText = document.getElementById(`error-${f}`);
            if (errorText) errorText.textContent = '';
        });
        input.addEventListener('blur', () => {
            setTimeout(() => {
                if (!document.activeElement || !document.activeElement.closest('.input-group')) {
                    resetInfoCard();
                }
            }, 200);
        });
    }
});

// Default button
const defaultBtn = document.getElementById("defaultBtn");
if (defaultBtn) {
    defaultBtn.addEventListener("click", () => {
        fields.forEach(f => {
            const input = document.getElementById(f);
            if(input){
                input.value = defaultValues[f];
                input.classList.remove('error');
                const errorText = document.getElementById(`error-${f}`);
                if (errorText) errorText.textContent = '';
            }
        });
        hideResult();
        resetInfoCard();
    });
}

// Submit
const waterForm = document.getElementById("waterForm");
if (waterForm) {
    waterForm.addEventListener("submit", async (e) => {
        e.preventDefault();

        // Validation
        let isValid = true;
        let firstErrorField = null;

        fields.forEach(f => {
            const input = document.getElementById(f);
            const errorText = document.getElementById(`error-${f}`);
            if (!input.value || input.value.trim() === "") {
                input.classList.add('error');
                if (errorText) errorText.textContent = 'Required';
                isValid = false;
                if (!firstErrorField) firstErrorField = f;
            } else if (isNaN(parseFloat(input.value))) {
                input.classList.add('error');
                if (errorText) errorText.textContent = 'Invalid number';
                isValid = false;
                if (!firstErrorField) firstErrorField = f;
            }
        });

        if (!isValid) {
            showInfo("⚠️ Validation Error", "Please fill in all fields with valid numeric values.", true);
            if (firstErrorField) document.getElementById(firstErrorField).focus();
            return;
        }

        hideResult();
        showLoading();

        const data = {};
        fields.forEach(f => {
            data[f] = parseFloat(document.getElementById(f).value);
        });

        try {
            const res = await fetch("/predict", {
                method: "POST",
                headers: {"Content-Type": "application/json"},
                body: JSON.stringify(data)
            });

            if (!res.ok) throw new Error('API error');
            
            const result = await res.json();
            hideLoading();
            showResult(result.result);

        } catch (err) {
            hideLoading();
            showInfo("❌ Error", "Could not connect to the prediction service. Make sure the server is running.", true);
        }
    });
}

// UI functions
function showLoading(){
    const loading = document.getElementById("loading");
    if (loading) loading.classList.remove("hidden");
}

function hideLoading(){
    const loading = document.getElementById("loading");
    if (loading) loading.classList.add("hidden");
}

function showResult(text){
    const resultCard = document.getElementById("resultCard");
    const resultIcon = document.getElementById("resultIcon");
    const resultTitle = document.getElementById("resultTitle");
    const resultMessage = document.getElementById("resultMessage");

    if (!resultCard) return;

    resultCard.classList.remove("hidden", "safe", "unsafe");

    if(text.includes("Safe") && !text.includes("Not Safe")){
        resultCard.classList.add("safe");
        resultIcon.textContent = "✅";
        resultTitle.textContent = "Water is Safe";
        resultMessage.textContent = text;
    } else {
        resultCard.classList.add("unsafe");
        resultIcon.textContent = "❌";
        resultTitle.textContent = "Water is Not Safe";
        resultMessage.textContent = text;
    }
}

function hideResult(){
    const resultCard = document.getElementById("resultCard");
    if (resultCard) resultCard.classList.add("hidden");
}

});
