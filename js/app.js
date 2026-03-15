const mobileMenuBtn = document.getElementById('mobileMenuBtn');
const navMenu = document.getElementById('navMenu');
const contactForm = document.getElementById('contactForm');
const formStatus = document.getElementById('formStatus');

mobileMenuBtn.addEventListener('click', () => {
  navMenu.classList.toggle('active');
});

contactForm && contactForm.addEventListener('submit', async (event) => {
  event.preventDefault();
  const name = document.getElementById('name').value.trim();
  const email = document.getElementById('email').value.trim();
  const message = document.getElementById('message').value.trim();

  if (!name || !email || !message) {
    formStatus.textContent = 'Please fill in all fields.';
    formStatus.style.color = '#b91c1c';
    return;
  }

  formStatus.textContent = 'Sending your message...';
  formStatus.style.color = '#0f172a';

  try {
    const response = await fetch('/api/contact', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ name, email, message }),
    });

    const result = await response.json();

    if (!response.ok || !result.success) {
      throw new Error(result.error || 'Submission failed.');
    }

    formStatus.textContent = 'Thanks, your message is received! We will contact you shortly.';
    formStatus.style.color = '#065f46';
    contactForm.reset();
  } catch (err) {
    formStatus.textContent = err.message || 'Network error, try again.';
    formStatus.style.color = '#b91c1c';
  }
});
