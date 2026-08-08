function predictDisease() {

    const input =
    document.getElementById(
        "imageInput"
    );

    const file =
    input.files[0];

    if (!file) {

        alert(
        "Please upload a leaf image"
        );

        return;
    }

    // Image preview
    const preview =
    document.getElementById(
        "preview"
    );

    preview.src =
    URL.createObjectURL(file);

    preview.style.display =
    "block";

    // Form data
    const formData =
    new FormData();

    formData.append(
        "file",
        file
    );

    // Loading state
    document.getElementById(
        "result"
    ).innerText =
    "Analyzing...";

    fetch("/predict", {

        method:"POST",

        body:formData
    })

    .then(response =>
        response.json()
    )

    .then(data => {

        // Plant
        document.getElementById(
            "plant"
        ).innerText =
        data.plant;

        // Disease
        document.getElementById(
            "result"
        ).innerText =
        data.prediction;

        // Confidence
        document.getElementById(
            "confidence"
        ).innerText =
        data.confidence + "%";

        // Severity
        document.getElementById(
            "severity"
        ).innerText =
        data.severity;

        // Status
        document.getElementById(
            "status"
        ).innerText =
        data.status;

        // AI Observation
        document.getElementById(
            "observation"
        ).innerText =
        data.observation;

        // Description
        document.getElementById(
            "description"
        ).innerText =
        data.description;

        // Treatment
        document.getElementById(
            "treatment"
        ).innerText =
        data.treatment;

        // Prevention
        document.getElementById(
            "prevention"
        ).innerText =
        data.prevention;

        // Fertilizer
        document.getElementById(
            "fertilizer"
        ).innerText =
        data.fertilizer;

        // Recovery
        document.getElementById(
            "recovery"
        ).innerText =
        data.recovery;

        // Time
        document.getElementById(
            "time"
        ).innerText =
        data.time;

    })

    .catch(error => {

        console.error(error);

        alert(
        "Prediction failed. Please try again."
        );
    });
}