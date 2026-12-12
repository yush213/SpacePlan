// Preferences screen (design: spaceplan-design/Preferences.dc.html)
// TODO: Type preferences in plain English, interpret them, then confirm the sliders. Uses POST /api/v1/rooms/{id}/preferences/interpret and PUT /api/v1/rooms/{id}/preferences.
export default function Preferences() {
  return (
    <section>
      <h1>Preferences</h1>
      <p>{'Type preferences in plain English, interpret them, then confirm the sliders. Uses POST /api/v1/rooms/{id}/preferences/interpret and PUT /api/v1/rooms/{id}/preferences.'}</p>
    </section>
  )
}
