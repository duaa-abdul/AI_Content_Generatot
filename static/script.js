
let generatedReport = "";

async function generateContent() {

    const topic = document.getElementById("topic").value.trim();

    const button = document.getElementById("generateBtn");
    const loading = document.getElementById("loading");
    const resultSection = document.getElementById("resultSection");
    const errorBox = document.getElementById("error");

    if (topic.length < 3) {
        alert("Please enter a valid topic.");
        return;
    }

    button.disabled = true;
    button.textContent = "Generating...";
    loading.classList.remove("hidden");
    resultSection.classList.add("hidden");
    errorBox.classList.add("hidden");

    try {

        const response = await fetch("/api/generate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ topic: topic })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Generation failed.");
        }

        generatedReport = data.report;

        document.getElementById("report").innerHTML =
            data.html_report;

        resultSection.classList.remove("hidden");

        resultSection.scrollIntoView({
            behavior: "smooth"
        });

    } catch (error) {

        errorBox.textContent = error.message;
        errorBox.classList.remove("hidden");

    } finally {

        button.disabled = false;
        button.textContent = "Generate Article →";
        loading.classList.add("hidden");
    }
}

function downloadReport() {

    if (!generatedReport) return;

    const blob = new Blob(
        [generatedReport],
        { type: "text/markdown" }
    );

    const url = URL.createObjectURL(blob);

    const link = document.createElement("a");
    link.href = url;
    link.download = "AI_Content_Report.md";
    link.click();

    URL.revokeObjectURL(url);
}