document.addEventListener("DOMContentLoaded", () => {
  const sidebar = document.getElementById("sidebar");
  const sidebarOverlay = document.getElementById("sidebarOverlay");
  const hamburgerBtn = document.getElementById("hamburgerBtn");
  const closeSidebarBtn = document.getElementById("closeSidebarBtn");
  const chatThread = document.getElementById("chatThread");
  const welcomeCard = document.getElementById("welcomeCard");
  const chatForm = document.getElementById("chatForm");
  const userQuery = document.getElementById("userQuery");
  const typingIndicator = document.getElementById("typingIndicator");
  const clearChatBtn = document.getElementById("clearChatBtn");
  const reingestBtn = document.getElementById("reingestBtn");
  const toastContainer = document.getElementById("toastContainer");

  // Mobile Drawer Toggle Handlers
  function openMobileSidebar() {
    sidebar.classList.add("mobile-open");
    sidebarOverlay.classList.add("active");
  }

  function closeMobileSidebar() {
    sidebar.classList.remove("mobile-open");
    sidebarOverlay.classList.remove("active");
  }

  if (hamburgerBtn) hamburgerBtn.addEventListener("click", openMobileSidebar);
  if (closeSidebarBtn) closeSidebarBtn.addEventListener("click", closeMobileSidebar);
  if (sidebarOverlay) sidebarOverlay.addEventListener("click", closeMobileSidebar);

  // Auto-resize textarea
  userQuery.addEventListener("input", () => {
    userQuery.style.height = "auto";
    userQuery.style.height = `${Math.min(userQuery.scrollHeight, 120)}px`;
  });

  // Handle Enter key submit
  userQuery.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      chatForm.dispatchEvent(new Event("submit"));
    }
  });

  // Category & Quick Chip clicks
  document.querySelectorAll(".cat-btn, .chip").forEach((btn) => {
    btn.addEventListener("click", () => {
      const query = btn.getAttribute("data-query");
      if (query) {
        userQuery.value = query;
        closeMobileSidebar();
        chatForm.dispatchEvent(new Event("submit"));
      }
    });
  });

  // Re-ingest FAQs Handler
  if (reingestBtn) {
    reingestBtn.addEventListener("click", async () => {
      reingestBtn.disabled = true;
      reingestBtn.innerHTML = "⏳ Building Vector Index...";
      showToast("Ingesting 1,200+ FAQs into ChromaDB...");

      try {
        const response = await fetch("/api/ingest", { method: "POST" });
        const data = await response.json();
        if (response.ok) {
          showToast("✅ 1,200+ FAQs indexed in ChromaDB successfully!");
        } else {
          showToast(`⚠️ Ingestion note: ${data.error || "Failed"}`);
        }
      } catch (err) {
        showToast("⚠️ Could not reach server for ingestion.");
      } finally {
        reingestBtn.disabled = false;
        reingestBtn.innerHTML = "🔄 Re-ingest 1200+ FAQs";
      }
    });
  }

  // Clear chat thread
  if (clearChatBtn) {
    clearChatBtn.addEventListener("click", () => {
      chatThread.innerHTML = "";
      if (welcomeCard) {
        chatThread.appendChild(welcomeCard);
        welcomeCard.style.display = "block";
      }
      showToast("Chat history cleared");
    });
  }

  // Form Submit Handler
  chatForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const queryText = userQuery.value.trim();
    if (!queryText) return;

    // Hide welcome card on first message
    if (welcomeCard) {
      welcomeCard.style.display = "none";
    }

    // Append User Message
    appendMessage(queryText, "user");
    userQuery.value = "";
    userQuery.style.height = "auto";

    // Show Typing Indicator & Scroll
    typingIndicator.classList.remove("hidden");
    scrollToBottom();

    try {
      const response = await fetch("/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: queryText }),
      });

      const data = await response.json();
      typingIndicator.classList.add("hidden");

      if (response.ok) {
        appendMessage(data.answer, "assistant", data.sources);
      } else {
        appendMessage(`⚠️ Note: ${data.error || "Something went wrong."}`, "assistant");
      }
    } catch (err) {
      typingIndicator.classList.add("hidden");
      appendMessage("⚠️ Connection error: Could not reach the server.", "assistant");
    }

    scrollToBottom();
  });

  function appendMessage(text, sender, sources = []) {
    const msgDiv = document.createElement("div");
    msgDiv.className = `message ${sender}`;

    const bubble = document.createElement("div");
    bubble.className = "message-bubble";

    if (sender === "assistant") {
      bubble.innerHTML = formatMarkdown(text);
    } else {
      bubble.textContent = text;
    }

    msgDiv.appendChild(bubble);

    chatThread.appendChild(msgDiv);
    scrollToBottom();
  }

  function formatMarkdown(str) {
    let html = escapeHtml(str);
    // Bold **text**
    html = html.replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>");
    // Bullet points (* or -)
    html = html.replace(/^[*-]\s+(.*)$/gm, "• $1<br>");
    // Numbered lists
    html = html.replace(/^(\d+)\.\s+(.*)$/gm, "<strong>$1.</strong> $2<br>");
    // Paragraph breaks
    html = html.replace(/\n\n/g, "<br><br>");
    html = html.replace(/\n/g, "<br>");
    return html;
  }

  function escapeHtml(text) {
    return text
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#039;");
  }

  function scrollToBottom() {
    chatThread.scrollTop = chatThread.scrollHeight;
  }

  function showToast(msg) {
    const toast = document.createElement("div");
    toast.className = "toast";
    toast.textContent = msg;
    toastContainer.appendChild(toast);
    setTimeout(() => {
      toast.remove();
    }, 4000);
  }
});
