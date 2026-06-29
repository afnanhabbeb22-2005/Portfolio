/* ===========================        TYPING ANIMATION=========================== */
const words = [
    "Web Developer",
    "Frontend Engineer",
    "UI Designer",
    "JavaScript Developer"
];

let index = 0;
let charIndex = 0;
let currentWord = "";
let isDeleting = false;

function typeEffect(){
    currentWord = words[index];
    if(!isDeleting){
        document.getElementById("typing").textContent =
        currentWord.substring(0,charIndex++);
        if(charIndex > currentWord.length){
            isDeleting = true;
            setTimeout(typeEffect,1000);
            return;
        }
    }else{
        document.getElementById("typing").textContent =
        currentWord.substring(0,charIndex--);
        if(charIndex==0){
            isDeleting=false;
            index++;
            if(index==words.length){
                index=0;
            }
        }
    }
    setTimeout(typeEffect,isDeleting?60:120);
}

typeEffect();

/* ===========================        COLOR BUTTON=========================== */
const colorBtn=document.getElementById("colorBtn");
const colors=["#3B82F6","#8B5CF6","#06B6D4","#22C55E","#F97316","#EF4444"];
colorBtn.addEventListener("click",()=>{
    const randomColor=colors[Math.floor(Math.random()*colors.length)];
    colorBtn.style.background=randomColor;
});

/* ===========================      GREETING=========================== */
const greetBtn=document.getElementById("greetBtn");
const greeting=document.getElementById("greeting");
greetBtn.addEventListener("click",()=>{
    const hour=new Date().getHours();
    let message="";
    if(hour<12){
        message="🌅 Good Morning!";
    }else if(hour<18){
        message="☀️ Good Afternoon!";
    }else{
        message="🌙 Good Evening!";
    }
    greeting.innerHTML=message;
});

/* ===========================        CALCULATOR=========================== */
document.getElementById("calcBtn").addEventListener("click",()=>{
    const num1=parseFloat(document.getElementById("num1").value)||0;
    const num2=parseFloat(document.getElementById("num2").value)||0;
    document.getElementById("result").innerHTML=num1+num2;
});

/* ===========================        PROGRESS BARS ANIMATION=========================== */
function animateProgressBars(){
    const progressBars=document.querySelectorAll('.progress-bar');
    progressBars.forEach(bar=>{
        const percent=bar.getAttribute('data-percent');
        bar.style.setProperty('--width', percent + '%');
        bar.style.width=percent + '%';
    });
}

const skillsSection=document.querySelector('.skills-container');
if(skillsSection){
    const observer=new IntersectionObserver((entries)=>{
        entries.forEach(entry=>{
            if(entry.isIntersecting){
                animateProgressBars();
                observer.unobserve(entry.target);
            }
        });
    });
    observer.observe(skillsSection);
}

/* ===========================        ANIMATED COUNTERS=========================== */
function animateCounters(){
    const statNumbers=document.querySelectorAll('.stat-number');
    statNumbers.forEach(stat=>{
        const target=parseInt(stat.getAttribute('data-target'));
        const duration=2000;
        const increment=target/(duration/16);
        let current=0;
        
        const counter=setInterval(()=>{
            current+=increment;
            if(current>=target){
                stat.textContent=target;
                clearInterval(counter);
            }else{
                stat.textContent=Math.floor(current);
            }
        }, 16);
    });
}

const statsGrid=document.querySelector('.stats-grid');
if(statsGrid){
    const observer=new IntersectionObserver((entries)=>{
        entries.forEach(entry=>{
            if(entry.isIntersecting){
                animateCounters();
                observer.unobserve(entry.target);
            }
        });
    });
    observer.observe(statsGrid);
}
