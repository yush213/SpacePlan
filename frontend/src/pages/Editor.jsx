// Layout editor screen (design: spaceplan-design/Editor.dc.html)
// TODO: Drag furniture on the room plan; each move is checked with POST /api/v1/layouts/validate.
export default function Editor() {
  return (
    <section>
      <h1>Layout editor</h1>
      <p>{'Drag furniture on the room plan; each move is checked with POST /api/v1/layouts/validate.'}</p>
    </section>
  )
}
