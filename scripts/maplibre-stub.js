window.__calls=[];
window.maplibregl={
 LngLatBounds:function(){this.pts=[];this.extend=function(p){this.pts.push(p);return this;};},
 NavigationControl:function(){},
 Popup:function(){var o=false;this.setDOMContent=function(){return this};this.isOpen=function(){return o};this.remove=function(){o=false};this._t=function(){o=!o}},
 Marker:function(opts){this.el=opts.element;this.setLngLat=function(){return this};this.setPopup=function(p){this.p=p;return this};
   this.addTo=function(m){document.getElementById('map').appendChild(this.el);return this};this.getPopup=function(){return this.p};this.togglePopup=function(){this.p._t();__calls.push('popup')}},
 Map:function(o){var h={};this.addControl=function(){};this.on=function(e,f){h[e]=f;if(e==='load')setTimeout(f,10)};
   this.addSource=function(){};this.addLayer=function(l){__calls.push('layer:'+l.id+':'+l.paint['line-color'])};
   this.setPaintProperty=function(){};this.fitBounds=function(b){__calls.push('fit:'+b.pts.length)};this.getZoom=function(){return 7};this.flyTo=function(){__calls.push('fly')};}
};
