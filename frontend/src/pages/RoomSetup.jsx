// Room setup screen (design: spaceplan-design/Main.dc.html)
// TODO: Enter room size, doors, windows, obstacles and choose furniture. Sends POST /api/v1/rooms.
export default function RoomSetup() {
  return (
    <section>
      <h1>Room setup</h1>
      <p>{'Enter room size, doors, windows, obstacles and choose furniture. Sends POST /api/v1/rooms.'}</p>
    </section>
  )
}
