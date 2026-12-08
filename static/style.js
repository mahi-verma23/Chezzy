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
// distance calc btwn 2 points
function distanceInMeters(lat1,lng1,lat2,lng2){
    const R=6371000;
    const toRadians=degrees=>degrees*Math.PI/180;

    const dLat=toRadians(lat2-lat1);
    const dlLong=toRadians(lng2-lng1);

    const a=
        Math.sin(dLat/2) ** 2+
        Math.cos(toRadians(lat1))*
        Math.cos(toRadians(lat2))*
        Math.sin(dlLong/2)**2;
    const c=2*Math.atan2(Math.sqrt(a),Math.sqrt(1-a));

    return R*c;
}
function formatDistance(meters){
    if(meters<1000){
        return `${Math.round(meters)}m`;
    }
    return `${(meters/1000).toFixed(1)}km`;
}
