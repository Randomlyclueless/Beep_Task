// ==========================================
// Configuration
// ==========================================

const JOBS_PER_PAGE = 10;
const API_BASE_URL = "";

let allJobs = [];
let currentPage = 1;

// ==========================================
// DOM Elements
// ==========================================

const searchForm = document.getElementById("search-form");
const roleInput = document.getElementById("role");
const citySelect = document.getElementById("city");
const fresherCheckbox = document.getElementById("fresher-only");

const jobList = document.getElementById("job-list");
const jobCount = document.getElementById("job-count");
const message = document.getElementById("message");

// ==========================================
// Fetch Jobs from Search API
// ==========================================

async function fetchJobs() {
  const city = citySelect.value;
  const keyword = roleInput.value.trim();
  const fresherOnly = fresherCheckbox.checked;

  const params = new URLSearchParams();

  if (city) {
    params.append("city", city);
  }

  if (keyword) {
    params.append("q", keyword);
  }

  params.append("fresher_only", fresherOnly);

  const url = `${API_BASE_URL}/jobs?${params.toString()}`;

  jobList.innerHTML = "";
  message.textContent = "Loading jobs...";

  try {
    const response = await fetch(url);

    if (!response.ok) {
      throw new Error("Unable to fetch jobs");
    }

    const data = await response.json();

    displayJobs(data.jobs);
  } catch (error) {
    console.error("Fetch error:", error);

    allJobs = [];
    currentPage = 1;

    jobCount.textContent = "0 jobs";
    message.textContent = "Could not connect to the job API. Please try again.";

    renderPagination(0);
  }
}

// ==========================================
// Store Search Results and Reset Pagination
// ==========================================

function displayJobs(jobs) {
  allJobs = jobs;
  currentPage = 1;

  jobCount.textContent = `${allJobs.length} jobs found`;

  renderCurrentPage();
}

// ==========================================
// Display Current Page (10 Jobs)
// ==========================================

function renderCurrentPage() {
  jobList.innerHTML = "";

  const totalJobs = allJobs.length;

  const totalPages = Math.ceil(totalJobs / JOBS_PER_PAGE);

  if (totalJobs === 0) {
    message.textContent = "No matching jobs found. Try changing your search.";

    renderPagination(0);
    return;
  }

  message.textContent = "";

  // Calculate which 10 records to display
  const startIndex = (currentPage - 1) * JOBS_PER_PAGE;

  const endIndex = startIndex + JOBS_PER_PAGE;

  const currentJobs = allJobs.slice(startIndex, endIndex);

  // Create job cards
  currentJobs.forEach((job) => {
    const card = document.createElement("article");
    card.className = "job-card";

    // Job title
    const title = document.createElement("h3");
    title.textContent = job.title;

    // Company name
    const company = document.createElement("p");
    company.className = "company";
    company.textContent = job.company;

    // Job details
    const details = document.createElement("div");
    details.className = "job-details";

    const city = document.createElement("span");
    city.className = "tag";
    city.textContent = job.city;

    const experience = document.createElement("span");
    experience.className = "tag";
    experience.textContent = job.experience;

    details.append(city, experience);

    // Posted date
    const date = document.createElement("p");
    date.className = "date";
    date.textContent = `Posted on: ${job.posted_on}`;

    card.append(title, company, details, date);

    // Apply link
    if (job.url && /^https?:\/\//i.test(job.url)) {
      const applyLink = document.createElement("a");

      applyLink.className = "apply";
      applyLink.href = job.url;
      applyLink.target = "_blank";
      applyLink.rel = "noopener noreferrer";
      applyLink.textContent = "View job →";

      card.appendChild(applyLink);
    }

    jobList.appendChild(card);
  });

  // Update pagination buttons
  renderPagination(totalPages);
}

// ==========================================
// Pagination Controls
// ==========================================

function renderPagination(totalPages) {
  let pagination = document.getElementById("pagination");

  // Create pagination container if it doesn't exist
  if (!pagination) {
    pagination = document.createElement("div");
    pagination.id = "pagination";

    document.querySelector(".results").appendChild(pagination);
  }

  pagination.innerHTML = "";

  // No pagination needed for one page
  if (totalPages <= 1) {
    return;
  }

  // Previous button
  const previousButton = document.createElement("button");

  previousButton.textContent = "Previous";
  previousButton.disabled = currentPage === 1;

  previousButton.addEventListener("click", () => {
    if (currentPage > 1) {
      currentPage--;

      renderCurrentPage();
      scrollToResults();
    }
  });

  pagination.appendChild(previousButton);

  // Page number buttons
  for (let page = 1; page <= totalPages; page++) {
    const pageButton = document.createElement("button");

    pageButton.textContent = page;

    pageButton.className = page === currentPage ? "active-page" : "page-number";

    pageButton.addEventListener("click", () => {
      currentPage = page;

      renderCurrentPage();
      scrollToResults();
    });

    pagination.appendChild(pageButton);
  }

  // Next button
  const nextButton = document.createElement("button");

  nextButton.textContent = "Next";
  nextButton.disabled = currentPage === totalPages;

  nextButton.addEventListener("click", () => {
    if (currentPage < totalPages) {
      currentPage++;

      renderCurrentPage();
      scrollToResults();
    }
  });

  pagination.appendChild(nextButton);
}

// ==========================================
// Scroll to Results After Page Change
// ==========================================

function scrollToResults() {
  document.querySelector(".results").scrollIntoView({
    behavior: "smooth",
    block: "start",
  });
}

// ==========================================
// Populate City Dropdown
// ==========================================

async function loadCities() {
  try {
    const response = await fetch(`${API_BASE_URL}/jobs?fresher_only=true`);

    if (!response.ok) {
      throw new Error("Unable to load cities");
    }

    const data = await response.json();

    const cities = [...new Set(data.jobs.map((job) => job.city))].sort();

    cities.forEach((cityName) => {
      const option = document.createElement("option");

      option.value = cityName;
      option.textContent = cityName;

      citySelect.appendChild(option);
    });
  } catch (error) {
    console.error("City loading error:", error);
  }
}

// ==========================================
// Search Form Event
// ==========================================

searchForm.addEventListener("submit", (event) => {
  event.preventDefault();

  fetchJobs();
});

// ==========================================
// Filter Events
// ==========================================

citySelect.addEventListener("change", fetchJobs);

fresherCheckbox.addEventListener("change", fetchJobs);

// ==========================================
// Initial Application Load
// ==========================================

async function init() {
  await loadCities();

  await fetchJobs();
}

init();
