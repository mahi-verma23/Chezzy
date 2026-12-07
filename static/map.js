// const defaultCenter=[28.5355, 77.3910];
// const defaultZoom=16;
//map toast
let toastTime;
function showToast(text,type="success"){
    const toast=document.getElementById("maptoa");
    if(!toast)return;
    clearTimeout(toastTime);
    toast.textContent=text;
    toast.className="maptoa show";
    if(type === "error"){
        toast.classList.add("error");
        
    }
    toastTime=setTimeout(()=>{
        toast.classList.remove("show");

    },4000); 
}
const mapElement=document.getElementById("map");
const wrapper=document.getElementById("mapwrap");
let map = null;
if(mapElement && wrapper){
    map = new L.LeafletMap("map",{
        center: [0, 0],zoom:16,zoomControl:false,minZoom:12,maxZoom:19,tap:true,zoomControl:true
    });
    new L.TileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'}).addTo(map);
}

const statusPill=document.getElementById("locstat");

const recenterbtn=document.getElementById("recenter");
const avatar=wrapper.dataset.avatar;
console.log("Avatar URL:", avatar);
let userMarker=null;

const savedLocation=localStorage.getItem("chezzy_location");
if(savedLocation){
    try{
        const coords=JSON.parse(savedLocation);

        if(
            Number.isFinite(coords.lat)&&
            Number.isFinite(coords.lng) &&
            Math.abs(coords.lat)<=90 &&
            Math.abs(coords.lng)<=180 
        ){
            map.setView([coords.lat,coords.lng],16);
            updateMarker(coords.lat,coords.lng);
            statusPill.textContent="Checking your location";
        }else{
            localStorage.removeItem("chezzy_location");
        }
    }catch{
        localStorage.removeItem("chezzy_location");
    }
}
    function updateMarker(lat,lng){
        const icon=new L.DivIcon({
            html:`<img src="${avatar}" class="user-map-avatar">`,
            className:"user-map-icon",
            iconSize:[42,42],
            iconAnchor:[21,21]

        });
        if(userMarker){
            userMarker.setLatLng([lat,lng]);
            userMarker.setIcon(icon);
        }
        else{
            userMarker=new L.Marker([lat,lng],{
                icon:icon,
                zIndexOffset:1000

            }).addTo(map);
        }
    }
    function updateLocation(){   //current location extract
        statusPill.textContent="finding youu....";
        if(!navigator.geolocation){
            statusPill.textContent="Couldn't access your location. Please allow to continue";
            return;
        }
        navigator.geolocation.getCurrentPosition(
            function (position){
                const lat=position.coords.latitude;
                const lng=position.coords.longitude;
                localStorage.setItem(
                    "chezzy_location",
                    JSON.stringify({lat,lng})
                );
                map.setView([lat,lng],16);
                updateMarker(lat,lng);
                statusPill.textContent="You're here!";
                showToast("Your location has been updated!");
            },
            function (error){
                if (userMarker) {
                    statusPill.textContent = "Couldn't find you. Showing your last saved location.";
                } else if(error.code==error.PERMISSION_DENIED){
                    statusPill.textContent="Couldn't find you.Allow your location to see cafes near you.";
                    showToast("Unable to update your location","error");

                }
                else{
                    statusPill.textContent="Couldn't find you. Please try again.";
                    showToast("Unable to update your location","error");

                }
                showToast("Unable to update your location","error");
            },
            {
                enableHighAccuracy:true,
                timeout:10000,
                maximumAge:0
            }
        );

    }
    recenterbtn.addEventListener("click",updateLocation);
    updateLocation();

