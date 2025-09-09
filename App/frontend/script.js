document.getElementById("predictForm").addEventListener("submit", async function(e) {
  e.preventDefault();

  const formData = new FormData(this);
  const data = Object.fromEntries(formData.entries());

  try {
    // Fetch predictions
    const response = await fetch("http://127.0.0.1:5000/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data)
    });

    const results = await response.json();

    // Build results HTML
    let html = "<h3>Top 3 Predicted Diseases</h3><ul>";
    results.forEach((r, idx) => {
      html += `
        <li>
          <b>${r.disease}</b> – ${r.confidence}%
          <div class="confidence-bar">
            <div class="confidence-fill" style="width:${r.confidence}%;"></div>
          </div>
          <span class="specialist">Recommended Specialist: ${r.specialist}</span><br>
          <button class="know-more-btn" data-disease="${r.disease}" data-specialist="${r.specialist}" data-target="info-${idx}">
            Know More
          </button>
          <div class="extra-info" id="info-${idx}" style="max-height:0; overflow:hidden; transition:max-height 0.3s ease;"></div>
        </li>`;
    });
    html += "</ul>";

    document.getElementById("results").innerHTML = html;

    // Add click listeners for Know More buttons
    document.querySelectorAll(".know-more-btn").forEach(btn => {
      btn.addEventListener("click", async function() {
        const disease = this.getAttribute("data-disease");
        const specialist = this.getAttribute("data-specialist");
        const targetId = this.getAttribute("data-target");
        const target = document.getElementById(targetId);

        // Collapse if already open
        if (target.classList.contains("open")) {
          target.style.maxHeight = null;
          target.classList.remove("open");
          this.textContent = "Know More";
          return;
        }

        // Load info and doctor details if not loaded
        if (!target.dataset.loaded) {
          try {
            const [infoRes, doctorRes] = await Promise.all([
              fetch(`http://127.0.0.1:5000/know_more?disease=${encodeURIComponent(disease)}`),
              fetch(`http://127.0.0.1:5000/doctor_details?specialist=${encodeURIComponent(specialist)}`)
            ]);

            const info = await infoRes.json();
            const doctors = await doctorRes.json();

            // Build doctor HTML with Call Now / Email Now buttons
            let doctorHtml = '<h4>Doctor Details:</h4><ul>';
            doctors.forEach(doc => {
              doctorHtml += `
                <li>
                  <b>${doc['doctor name']}</b> (${doc['speciality']})<br>
                  📍 ${doc['location']}<br>
                  <a href="tel:${doc['phone no']}" class="doctor-btn">Call Now</a>
                  <a href="mailto:${doc['email']}" class="doctor-btn">Email Now</a>
                </li>`;
            });
            doctorHtml += '</ul>';

            // Insert disease info + doctor info
            target.innerHTML = `
              <p><b>Description:</b> ${info.description}</p>
              <p><b>Symptoms:</b> ${info.symptoms}</p>
              ${doctorHtml}
            `;
            target.dataset.loaded = "true";
          } catch (err) {
            target.innerHTML = "<p style='color:red;'>Error loading details</p>";
            console.error(err);
          }
        }

        // Expand panel
        target.classList.add("open");
        target.style.maxHeight = target.scrollHeight + "px";
        this.textContent = "Hide Info";
      });
    });

  } catch (err) {
    document.getElementById("results").innerHTML = "<p style='color:red;'>Error: Could not connect to backend</p>";
    console.error(err);
  }
});
