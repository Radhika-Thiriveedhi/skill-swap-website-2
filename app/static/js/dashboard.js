// SkillSwap - Dashboard Interactivity
document.addEventListener('DOMContentLoaded', function () {
    // Number counter animation for stats
    const counters = document.querySelectorAll('.stat-number[data-target]');
    counters.forEach(counter => {
        const updateCount = () => {
            const target = +counter.getAttribute('data-target');
            const count = +counter.innerText;
            const inc = target / 20;

