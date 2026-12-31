
const $ = id => document.getElementById(id);

let questions = [];
const scores = {};

// Create HTML elements safely
function el(tag, text, parent) {
    const e = document.createElement(tag);
    e.textContent = text;
    parent.appendChild(e);
    return e;
}

// Update dashboard progress
function updateProgress() {
    const total = questions.length;
    const answered = Object.keys(scores).length;

    const percent = total
        ? Math.round((answered / total) * 100)
        : 0;

    $("totalQuestions").textContent = total;
    $("answeredQuestions").textContent = answered;
    $("progressPercent").textContent = percent + "%";

    $("progressLabel").textContent =
        `${answered} / ${total} completed`;

    $("progressBar").style.width = percent + "%";
}

// Create question card
function card(q, parent, index) {

    const c = el("div", "", parent);
    c.className = "card";

    const top = el("div", "", c);
    top.className = "card-top";

    const category = el("span", q.category, top);
    category.className = "category";

    const difficulty = el("span", q.difficulty, top);
    difficulty.className =
        "difficulty " + String(q.difficulty).toLowerCase();

    const number = el("div", `QUESTION ${index + 1}`, c);
    number.className = "question-number";

    const question = el("p", q.question, c);
    question.className = "question";

    // Reference answer
    const details = el("details", "", c);
    details.className = "answer-details";

    el("summary", "👁 View Reference Answer", details);
    el("p", q.answer, details);

    // Rating section
    el("label", "How well do you know this?", c)
        .className = "rate-label";

    const options = el("div", "", c);
    options.className = "rating-options";

    const ratings = [
        ["0", "❌ Wrong"],
        ["0.5", "🟡 Partial"],
        ["1", "✅ Correct"]
    ];

    ratings.forEach(([value, label]) => {

        const btn = el("button", label, options);
        btn.className = "rating-btn";

        btn.type = "button";

        btn.onclick = () => {

            scores[q.id] = Number(value);

            // Update selected appearance
            options.querySelectorAll("button").forEach(b => {
                b.classList.remove("selected");
            });

            btn.classList.add("selected");

            updateProgress();
        };

    });

    return c;
}

// Load questions from backend
async function loadQuiz() {

    const quiz = $("quiz");

    quiz.textContent = "Loading questions...";

    try {

        const response = await fetch("/api/quiz");

        if (!response.ok) {
            throw new Error("Unable to load questions");
        }

        questions = await response.json();

        quiz.textContent = "";

        questions.forEach((q, index) => {
            card(q, quiz, index);
        });

        updateProgress();

    } catch (error) {

        quiz.textContent = "";

        el("p", error.message, quiz);

    }
}

// Generate personalized recommendations
$("go").onclick = async () => {

    const out = $("out");

    out.textContent = "";

    if (!Object.keys(scores).length) {

        el(
            "p",
            "⚠️ Please rate at least one question first.",
            out
        );

        return;
    }

    const btn = $("go");

    btn.disabled = true;
    btn.textContent = "Analyzing your performance...";

    try {

        const response = await fetch("/api/recommend", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({ scores })

        });

        if (!response.ok) {
            throw new Error("Could not generate recommendations");
        }

        const data = await response.json();

        // Weak topics
        const weakSection = el("div", "", out);
        weakSection.className = "result-card";

        el("h2", "🎯 Your Weak Topics", weakSection);

        if (data.weak_topics.length) {

            const topics = el("div", "", weakSection);
            topics.className = "topic-list";

            data.weak_topics.forEach(t => {

                const mastery = Math.round(t.mastery * 100);

                el(
                    "div",
                    `${t.topic} · ${mastery}% mastery`,
                    topics
                ).className = "topic";

            });

        } else {

            el(
                "p",
                "Excellent! No weak topics detected.",
                weakSection
            );

        }

        // Recommended questions
        const recommendationSection = el("div", "", out);
        recommendationSection.className = "result-card";

        el(
            "h2",
            "✨ Recommended Questions For You",
            recommendationSection
        );

        if (!data.recommendations.length) {

            el(
                "p",
                "No additional recommendations available.",
                recommendationSection
            );

        } else {

            data.recommendations.forEach((q, index) => {

                const item = el("div", "", recommendationSection);
                item.className = "recommendation-card";

                el(
                    "small",
                    `RECOMMENDATION ${index + 1} · ${q.category} · ${q.difficulty}`,
                    item
                );

                el("p", q.question, item);

                const details = el("details", "", item);

                el("summary", "View Answer", details);
                el("p", q.answer, details);

            });

        }

        // Scroll to results
        out.scrollIntoView({
            behavior: "smooth",
            block: "start"
        });

    } catch (error) {

        el("p", error.message, out);

    } finally {

        btn.disabled = false;
        btn.innerHTML = "✨ Generate My Recommendations →";

    }

};

// Start application
loadQuiz();
