// const defaultCenter=[28.5355, 77.3910];
// const defaultZoom=16;
const mapElement=document.getElementById("map");
if(mapElement){
    const Map = new L.LeafletMap("map",{
        center:[28.5355, 77.3910],zoom:16,zoomControl:false,minZoom:12,maxZoom:19,tap:true,zoomControl:true
    });
    new L.TileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'}).addTo(Map);
}