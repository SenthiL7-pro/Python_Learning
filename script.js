// Simple form handler (no backend)
document.querySelector('form')?.addEventListener('submit', function(e) {
    e.preventDefault();
    alert('Thank you for contacting XE2!');
    this.reset();
});
