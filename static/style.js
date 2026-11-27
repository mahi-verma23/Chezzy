const avatarImg = document.getElementById("avatarimg");
const avatarImages=window.avatarImages;
const selected=document.getElementById("selectedAvatar")

let currentIndex=0;
const prevBtn=document.getElementById("prev");
if (prevBtn) {
    prevBtn.addEventListener('click',function(){
        currentIndex=currentIndex-1;

        if(currentIndex<0){
            currentIndex=avatarImages.length-1;
        }
        avatarImg.src=avatarImages[currentIndex];
        selectedAvatar.value = avatarImages[currentIndex];
    });
}

const nextBtn=document.getElementById("next");

if(nextBtn){
    nextBtn.addEventListener('click',function(){
        currentIndex=currentIndex+1;
        if(currentIndex>=avatarImages.length){
            currentIndex=0;
        }
        avatarImg.src=avatarImages[currentIndex];
        selectedAvatar.value = avatarImages[currentIndex];
    });
}

if(selected && avatarImg){
    selected.value=avatarImages[currentIndex];
}

const flashMsg=document.querySelectorAll(".styling");
flashMsg.forEach(function(message){
    setTimeout(function(){
        message.style.transition="opacity 0.5s ease";
        message.style.opacity="0";

        setTimeout(function(){
        message.remove();
        },500);
    },3000);
    
});