window.__calls=[];window.__center=null;
window.maplibregl={
 LngLatBounds:function(){this.pts=[];this.extend=function(p){this.pts.push(p);return this;};},
 NavigationControl:function(){},
 Popup:function(){var o=false;var box=document.createElement('div');box.className='maplibregl-popup-content';
   this.setDOMContent=function(c){box.appendChild(c);return this};this.isOpen=function(){return o};this.remove=function(){o=false;box.remove()};
   this._t=function(){o=!o;if(o)document.getElementById('map').appendChild(box);else box.remove()}},
 Marker:function(opts){this.el=opts.element;this.setLngLat=function(){return this};this.setPopup=function(p){this.p=p;return this};
   this.addTo=function(m){document.getElementById('map').appendChild(this.el);return this};this.getPopup=function(){return this.p};this.togglePopup=function(){this.p._t();__calls.push('popup')}},
 Map:function(o){var h={};this.addControl=function(){};this.on=function(e,f){h[e]=f;if(e==='load')setTimeout(f,10)};
   this.addSource=function(){};this.addLayer=function(l){__calls.push('layer:'+l.id+':'+l.paint['line-color'])};
   this.setPaintProperty=function(){};this.fitBounds=function(b){__calls.push('fit:'+b.pts.length)};this.getZoom=function(){return 7};this.flyTo=function(f){__center=f.center;__calls.push('fly')};}
};
