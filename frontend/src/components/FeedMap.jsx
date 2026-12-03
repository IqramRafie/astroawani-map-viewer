import { useEffect } from "react";
import { MapContainer, TileLayer, Marker, Popup, useMap } from "react-leaflet";
import "leaflet/dist/leaflet.css";
import "../leafletIcons";

function FitBounds({ items }) {
  const map = useMap();
  useEffect(() => {
    if (items.length) map.fitBounds(items.map((i) => [i.lat, i.lon]));
  }, [items, map]);
  return null;
}

export default function FeedMap({ items }) {
  return (
    <MapContainer center={[4.2, 108]} zoom={5} style={{ height: "100%" }}>
      <TileLayer
        url="https://tile.openstreetmap.org/{z}/{x}/{y}.png"
        attribution="© OpenStreetMap contributors"
      />
      <FitBounds items={items} />
      {items.map((i) => (
        <Marker key={i.id} position={[i.lat, i.lon]}>
          <Popup>
            <b>{i.title}</b>
            <br />
            {i.place && <em>{i.place}</em>}
            {i.place && <br />}
            {i.summary}
            <br />
            <small>{i.published}</small>
            <br />
            <a href={i.link} target="_blank" rel="noopener noreferrer">Open</a>
          </Popup>
        </Marker>
      ))}
    </MapContainer>
  );
}