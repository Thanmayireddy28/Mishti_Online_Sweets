mishtee_css = """
/* Import elegant fonts */
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600&family=Inter:wght@300;400&display=swap');

/* Main Container */
.gradio-container {
    background-color: #FAF9F6 !important;
    font-family: 'Inter', sans-serif !important;
    color: #333333 !important;
    padding: 40px !important;
}

/* Headings - Using Serif for luxury feel */
h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    font-weight: 400 !important;
    letter-spacing: 0.05em !important;
    color: #333333 !important;
    margin-bottom: 1.5rem !important;
    text-transform: uppercase;
}

/* Buttons - Terracotta with sharp lines */
button.primary {
    background: #C06C5C !important;
    color: white !important;
    border: 1px solid #C06C5C !important;
    border-radius: 0px !important; /* No bubbly shapes */
    padding: 12px 24px !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.9rem !important;
    letter-spacing: 0.1em !important;
    transition: all 0.3s ease !important;
    box-shadow: none !important; /* No shadows */
}

button.primary:hover {
    background-color: transparent !important;
    color: #C06C5C !important;
}

/* Input Fields and Textboxes */
input, textarea {
    background-color: #FAF9F6 !important;
    border: 1px solid #333333 !important;
    border-radius: 0px !important;
    padding: 10px !important;
    box-shadow: none !important;
}

/* Data Tables - Clean Sans-Serif */
table {
    font-family: 'Inter', sans-serif !important;
    font-weight: 300 !important;
    border-collapse: collapse !important;
    width: 100% !important;
}

th, td {
    border: 1px solid #E0E0E0 !important;
    padding: 15px !important;
    text-align: left !important;
}

/* Whitespace & Layout */
.gap {
    gap: 40px !important;
}

/* Remove default Gradio styling */
.shadow-sm, .shadow-md, .shadow-lg {
    box-shadow: none !important;
}

.rounded-lg, .rounded-xl {
    border-radius: 0px !important;
}
"""
