// Generate stars on right side (#stars container)
const starsContainer = document.getElementById('stars');
const numStars = 120;  // More stars for full coverage

// Generate random star elements with random sizes and positions
for (let i = 0; i < numStars; i++) {
    const star = document.createElement('div');
    star.classList.add('star');

    // Random position inside the container
    star.style.top = Math.random() * 100 + '%';
    star.style.left = Math.random() * 100 + '%';

    // Random size
    const size = Math.random() * 2 + 1; // 1 to 3 px
    star.style.width = size + 'px';
    star.style.height = size + 'px';

    starsContainer.appendChild(star);

    // On hover - twinkle effect (blink bright)
    star.addEventListener('mouseenter', () => {
        star.classList.add('twinkle');
    });
    star.addEventListener('mouseleave', () => {
        star.classList.remove('twinkle');
    });
}
