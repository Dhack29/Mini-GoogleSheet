const rows = 5;
const cols = ["A", "B", "C", "D", "E"];

function Sheet({ cells, onEdit }) {
  return (
    <table border="1" cellPadding="8">
      <thead>
        <tr>
          <th></th>
          {cols.map((c) => (
            <th key={c}>{c}</th>
          ))}
        </tr>
      </thead>

      <tbody>
        {[...Array(rows)].map((_, r) => (
          <tr key={r}>
            <th>{r + 1}</th>
            {cols.map((c) => {
              const cellId = `${c}${r + 1}`;
              return (
                <td key={cellId}>
                  <input
                    value={cells[cellId] || ""}
                    onChange={(e) =>
                      onEdit(cellId, e.target.value)
                    }
                    style={{ width: "80px" }}
                  />
                </td>
              );
            })}
          </tr>
        ))}
      </tbody>
    </table>
  );
}

export default Sheet;
