// SkillSwap - Session Scheduling Interactivity
document.addEventListener('DOMContentLoaded', function () {
    const sessionTypeSelect = document.getElementById('session_type');
    const locationInput = document.getElementById('meeting_link_or_location');
    const locationLabel = document.querySelector('label[for="meeting_link_or_location"]');

    if (sessionTypeSelect && locationInput) {
        sessionTypeSelect.addEventListener('change', function () {
            if (this.value === 'in-person') {
                if (locationLabel) locationLabel.innerText = 'Meetup Location / Address';
                locationInput.setAttribute('placeholder', 'e.g. Starbucks downtown or city library study room');
            } else {
                if (locationLabel) locationLabel.innerText = 'Online Video Call Link';
                locationInput.setAttribute('placeholder', 'e.g. Google Meet or Zoom URL');
            }
        });
    }
});
