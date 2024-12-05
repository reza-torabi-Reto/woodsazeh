$('#sliderhome').carousel();
$('#btn-menu').click(function () {
  $('.box_menu').toggleClass('show_menu').animate();
   $('body').toggleClass('hide_scroll').animate();
});

$('#slider_villa_home').owlCarousel({
  loop: true,
  autoplay: true,
  margin: 10,
  nav: true,
  autoplayHoverPause : true,
  navText: ["<i class='fas fa-chevron-left'></i>", "<i class='fas fa-chevron-right'></i>"],
  responsive: {
    0: {
      items: 1
    },
    600: {
      items: 2
    },
    992: {
      items: 3
    },
    1200: {
      items: 4
    }
  }
});

$('#slider_list').owlCarousel({
  loop: true,
  autoplay: true,
  margin: 10,
  nav: true,
  autoplayHoverPause : true,
  navText: ["<i class='fas fa-chevron-left'></i>", "<i class='fas fa-chevron-right'></i>"],
  responsive: {
    0: {
      items: 1
    },
    768: {
      items: 2
    },
    992: {
      items: 3
    },
    1200: {
      items: 4
    }
  }
});


$('.maziat_slider').owlCarousel({
  loop: true,
  margin: 20,
  nav: true,
  autoplayHoverPause : true,
  navText: ["<i class='fas fa-chevron-left'></i>", "<i class='fas fa-chevron-right'></i>"],
  autoplay:true,
  responsive: {
    0: {
      items: 1,
    },
    768: {
      items: 2
    },
    992: {
      items: 3
    }
  }
});
// // video
const videoPlayer = document.getElementById("videoPlayer");
const video = document.getElementById("Video");
const playButton = document.getElementById("playButton");
const volume = document.getElementById("Volume");
const currentTimeElement = document.getElementById("Current");
const durationTimeElement = document.getElementById("Duration");
const progress = document.getElementById("videoProgress");
const progressBar = document.getElementById("videoProgressFilled");
const videoMute = document.getElementById("videoMute");
const fullScreen = document.getElementById("fullScreen");
//play and pause button
playButton.addEventListener('click', (e)=>{
  if(video.paused){
    video.play();
    $('#playButton').html("<i class='fas fa-pause'></i>");
  }else {
    video.pause();
    $('#playButton').html("<i class='fas fa-play'></i>");
  }
});

volume.addEventListener('mousemove', (e) =>{
  video.volume = e.target.value;
});
const currentTime = () => {
  let currentMinutes = Math.floor(video.currentTime / 60)
  let currentSeconds = Math.floor(video.currentTime - currentMinutes * 60)
  let durationMinutes = Math.floor(video.duration / 60)
  let durationSeconds = Math.floor(video.duration - durationMinutes * 60)

  currentTimeElement.innerHTML = `${currentMinutes}:${currentSeconds < 10 ? '0' + currentSeconds : currentSeconds}`
  durationTimeElement.innerHTML = `${durationMinutes}:${durationSeconds}`
}
video.addEventListener('timeupdate', currentTime);
video.addEventListener('timeupdate', ()=>{
  const percentage = (video.currentTime / video.duration) * 100;
  progressBar.style.width = `${percentage}%`;
});
progress.addEventListener('click', (e) =>{
  const progressTime = (e.offsetX / progress.offsetWidth) * video.duration;
  video.currentTime = progressTime;
});
videoMute.addEventListener('click',()=>{
  video.muted = !video.muted;
  videoMute.classList.toggle('muted');
});
fullScreen.addEventListener('click', ()=>{
  video.requestFullscreen();
});
// end video
// toggle show/hide
$('.btn_toggle').on('click', function () {
  $(this).parent().toggleClass("show_text");
  $(this).children().toggleClass("fa-chevron-down fa-chevron-up");
});

// slider single villa



var slideIndex = 1;
showSlides(slideIndex);

// Next/previous controls
function plusSlides(n) {
  showSlides(slideIndex += n);
}

// Thumbnail image controls
function currentSlide(n) {
  showSlides(slideIndex = n);
}

function showSlides(n) {
  var i;
  var slides = document.getElementsByClassName("mySlides");
  var dots = document.getElementsByClassName("dot");
  if (n > slides.length) {slideIndex = 1}
  if (n < 1) {slideIndex = slides.length}
  for (i = 0; i < slides.length; i++) {
      slides[i].style.display = "none";
  }
  for (i = 0; i < dots.length; i++) {
      dots[i].className = dots[i].className.replace(" active", "");
  }
  slides[slideIndex-1].style.display = "block";
  dots[slideIndex-1].className += " active";
} 


$('img').loadScroll(500);
