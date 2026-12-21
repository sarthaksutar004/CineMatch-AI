
const movieInput = document.getElementById("movie");
const movieList = document.getElementById("movie-list");
const methodInput = document.getElementById("method");
const countInput = document.getElementById("count");
const recommendButton = document.getElementById("recommend-btn");

const resultsSection = document.getElementById("results-section");
const resultsContainer = document.getElementById("results");
const errorBox = document.getElementById("error");

const resultsDescription = document.getElementById("results-description");
const resultCount = document.getElementById("result-count");


// Load movie titles
async function loadMovies() {
    try {
        const response = await fetch("/api/movies");

        if (!response.ok) {
            throw new Error("Could not load movies.");
        }

        const movieTitles = await response.json();

        movieTitles.forEach(title => {
            const option = document.createElement("option");
            option.value = title;
            movieList.appendChild(option);
        });

    } catch (error) {
        errorBox.textContent = error.message;
    }
}


// Create recommendation cards safely
function createMovieCard(movie, index) {

    const card = document.createElement("article");
    card.className = "movie-card";

    const cover = document.createElement("div");
    cover.className = "movie-cover";

    const coverTitle = document.createElement("div");
    coverTitle.className = "cover-title";
    coverTitle.textContent = movie.title;

    cover.appendChild(coverTitle);

    const info = document.createElement("div");
    info.className = "movie-info";

    const title = document.createElement("h3");
    title.textContent = movie.title;

    const genre = document.createElement("div");
    genre.className = "genre";
    genre.textContent = movie.genres;

    const ratingRow = document.createElement("div");
    ratingRow.className = "rating-row";

    const rating = document.createElement("span");
    rating.className = "rating";
    rating.textContent = `★ ${movie.rating.toFixed(2)}`;

    const match = document.createElement("span");
    match.className = "match";
    match.textContent = `${movie.match}% match`;

    ratingRow.append(rating, match);
    info.append(title, genre, ratingRow);
    card.append(cover, info);

    return card;
}


// Get recommendations
async function getRecommendations() {

    const movie = movieInput.value.trim();
    const method = methodInput.value;
    const count = Number(countInput.value);

    errorBox.textContent = "";

    if (!movie) {
        errorBox.textContent = "Please select or enter a movie.";
        movieInput.focus();
        return;
    }

    recommendButton.disabled = true;
    recommendButton.querySelector("span").textContent = "Finding movies...";
    resultsSection.classList.add("hidden");

    try {

        const response = await fetch("/api/recommend", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                movie: movie,
                method: method,
                count: count
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong.");
        }

        resultsContainer.replaceChildren();

        data.recommendations.forEach((movie, index) => {
            resultsContainer.appendChild(createMovieCard(movie, index));
        });

        resultsDescription.textContent =
            `${data.method} recommendations based on ${data.selected_movie}`;

        resultCount.textContent =
            `${data.recommendations.length} MOVIES`;

        resultsSection.classList.remove("hidden");

        resultsSection.scrollIntoView({
            behavior: "smooth",
            block: "start"
        });

    } catch (error) {

        errorBox.textContent = error.message;

    } finally {

        recommendButton.disabled = false;
        recommendButton.querySelector("span").textContent = "Find My Movies";
    }
}


recommendButton.addEventListener("click", getRecommendations);

movieInput.addEventListener("keydown", event => {
    if (event.key === "Enter") {
        getRecommendations();
    }
});

loadMovies();
