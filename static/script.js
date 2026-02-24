// document.addEventListener("DOMContentLoaded", () => {
//     const fileInput = document.querySelector('input[type="file"]');
//     fileInput.addEventListener('change', () => {
//         const fileName = fileInput.files[0].name;
//         const container = document.querySelector('.container');
//         const alertBox = document.createElement('div');
//         alertBox.className = 'alert';
//         alertBox.textContent = `File selected: ${fileName}`;
//         container.appendChild(alertBox);

//         setTimeout(() => {
//             alertBox.remove();
//         }, 2000);
//     });
// });


// async function upload(){

// let file = document.getElementById("fileInput").files[0];

// if(!file){
// alert("Please select a file");
// return;
// }

// let form = new FormData();
// form.append("file",file);

// let res = await fetch("/upload",{method:"POST",body:form});
// let data = await res.json();

// let box = document.getElementById("result");

// if(data.error){
// box.innerHTML = `<p class="danger">${data.error}</p>`;
// return;
// }

// let cls = data.danger ? "danger" : "safe";

// let html = `
// <h3 class="${cls}">
// ${data.danger ? "⚠ Dangerous file detected" : "✓ File is safe"}
// </h3>

// <p><b>Danger score :</b> ${data.score}%</p>
// `;

// if(data.reasons.length){
// html += "<b>Reasons :</b><ul>";
// data.reasons.forEach(r=>{
// html += `<li>${r}</li>`;
// });
// html += "</ul>";
// }

// if(data.danger_lines.length){
// html += "<b>Dangerous content area :</b><pre>";
// data.danger_lines.forEach(l=>{
// html += `Line ${l.line}: ${l.text}\n`;
// });
// html += "</pre>";
// }

// if(data.download_allowed){
// html += `<a href="/download/${data.file}">Download file</a>`;
// }else{
// html += `<p class="danger">Download blocked (dangerous file)</p>`;
// }

// box.innerHTML = html;

// updateHistory(data.history);
// }


// function updateHistory(list){

// let table = document.getElementById("historyTable");

// table.innerHTML = `
// <tr>
// <th>File</th>
// <th>Danger %</th>
// <th>Status</th>
// </tr>
// `;

// list.forEach(r=>{
// let row = table.insertRow();
// row.insertCell(0).innerText = r.file;
// row.insertCell(1).innerText = r.score;
// row.insertCell(2).innerText = r.status;
// });
// }



// function uploadFile() {
//     const fileInput = document.getElementById('fileInput');
//     const uploadBtn = document.getElementById('uploadBtn');
//     const loader = document.getElementById('loader');
//     const resultCard = document.getElementById('resultCard');
//     const body = document.getElementById('mainBody');

//     if (fileInput.files.length === 0) {
//         alert("Please select a file first.");
//         return;
//     }

//     const formData = new FormData();
//     formData.append('file', fileInput.files[0]);

//     // UI Reset & Loading
//     uploadBtn.disabled = true;
//     loader.classList.remove('hidden');
//     resultCard.classList.add('hidden');

//     fetch('/scan', {
//         method: 'POST',
//         body: formData
//     })
//     .then(response => response.json())
//     .then(data => {
//         loader.classList.add('hidden');
//         uploadBtn.disabled = false;
        
//         resultCard.classList.remove('hidden');
//         document.getElementById('statusHeader').innerText = data.result;
//         document.getElementById('explanationText').innerText = data.explanation;
        
//         // Update Risk Bar
//         const riskBar = document.getElementById('riskBar');
//         const riskPercent = document.getElementById('riskPercent');
//         riskBar.style.width = data.risk_score + "%";
//         riskPercent.innerText = data.risk_score + "%";

//         // Handle UI Color Shift
//         if (data.is_dangerous) {
//             body.style.background = "linear-gradient(135deg, #4b0000, #990000)"; // Dark Red Alert
//             riskBar.style.background = "#e74c3c";
//             resultCard.className = "danger-ui";
//         } else {
//             body.style.background = "linear-gradient(135deg, #0f0c29, #302b63, #24243e)"; // Normal Cyber
//             riskBar.style.background = "#2ecc71";
//             resultCard.className = "safe-ui";
//         }
//     })
//     .catch(err => {
//         alert("Error scanning file.");
//         loader.classList.add('hidden');
//         uploadBtn.disabled = false;
//     });
// }

// function resetUI() {
//     location.reload(); // Simplest way to reset everything
// }



function uploadFile() {
    const fileInput = document.getElementById('fileInput');
    const uploadBtn = document.getElementById('uploadBtn');
    const loader = document.getElementById('loader');
    const resultCard = document.getElementById('resultCard');
    const body = document.body;

    if (fileInput.files.length === 0) {
        alert("Please select a file first.");
        return;
    }

    const formData = new FormData();
    formData.append('file', fileInput.files[0]);

    // Reset UI before scan
    uploadBtn.disabled = true;
    loader.classList.remove('hidden');
    resultCard.classList.add('hidden');
    body.classList.remove('danger-mode'); // Reset background

    fetch('/scan', {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        loader.classList.add('hidden');
        uploadBtn.disabled = false;
        
        resultCard.classList.remove('hidden');
        document.getElementById('statusHeader').innerText = data.result;
        document.getElementById('explanationText').innerText = data.explanation;
        
        // Update Risk Bar & Text
        const riskBar = document.getElementById('riskBar');
        const riskPercent = document.getElementById('riskPercent');
        riskBar.style.width = data.risk_score + "%";
        riskPercent.innerText = "Threat Level: " + data.risk_score + "%";

        // Handle Alert UI
        if (data.is_dangerous) {
            body.classList.add('danger-mode'); // Turns everything Red & Fast
            riskBar.style.backgroundColor = "#ff4d4d";
            resultCard.className = "danger-ui";
        } else {
            body.classList.remove('danger-mode');
            riskBar.style.backgroundColor = "#2ecc71";
            resultCard.className = "safe-ui";
        }
    })
    .catch(err => {
        alert("Server error. Check if app.py is running.");
        loader.classList.add('hidden');
        uploadBtn.disabled = false;
    });
}

function resetUI() {
    location.reload();
}



