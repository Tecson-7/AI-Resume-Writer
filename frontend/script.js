async function generateResume() {

    const loader = document.getElementById("loader");
    const resultDiv = document.getElementById("result");

    loader.classList.remove("hidden");
    resultDiv.innerHTML = "";

    try {

        const data = {

            full_name: document.getElementById("full_name").value,
            email: document.getElementById("email").value,
            phone: document.getElementById("phone").value,
            location: document.getElementById("location").value,

            linkedin: document.getElementById("linkedin").value,
            github: document.getElementById("github").value,

            school_name: document.getElementById("school_name").value,
            school_grade: document.getElementById("school_grade").value,

            college_name: document.getElementById("college_name").value,
            degree: document.getElementById("degree").value,
            cgpa: document.getElementById("cgpa").value,
            graduation_year: document.getElementById("graduation_year").value,

            skills: document.getElementById("skills").value,

            projects: document.getElementById("projects").value,

            experience: document.getElementById("experience").value,

            certifications: document.getElementById("certifications").value,

            achievements: document.getElementById("achievements").value
        };

        const response = await fetch(
            "http://127.0.0.1:8000/generate",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(data)
            }
        );

        console.log("Status:", response.status);

        const result = await response.json();

        console.log(result);

        if (!response.ok) {
            throw new Error(result.detail || "Backend Error");
        }

        resultDiv.innerHTML = `
        
        <div class="resume-card">

            <h1>${data.full_name}</h1>
            
            <p>
                📧 ${data.email} |
                📞 ${data.phone} |
                📍 ${data.location}
            </p>

            <p>
                LinkedIn: ${data.linkedin}<br>
                GitHub: ${data.github}
            </p>

            <hr>

            <h2>Professional Summary</h2>
            <p>${result.summary || ""}</p>

            <h2>Education</h2>
            <p>${result.education || ""}</p>

            <h2>Technical Skills</h2>
            <p>${result.skills || ""}</p>

            <h2>Projects</h2>
            <p>${result.projects || ""}</p>

            <h2>Experience</h2>
            <p>${result.experience || ""}</p>

            <h2>Certifications</h2>
            <p>${result.certifications || ""}</p>

            <h2>Achievements</h2>
            <p>${result.achievements || ""}</p>

        </div>
        `;
    }

    catch(error){

        console.error(error);

        resultDiv.innerHTML = `
        <div class="resume-card">
            <h2>Error</h2>
            <p>${error.message}</p>
        </div>
        `;
    }

    finally{

        loader.classList.add("hidden");
    }
}