import logging
from mcp.server import MCPServer

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("omencp")

mcp = MCPServer("omencp", log_level="INFO")


@mcp.tool()
def calculate_percentage(obtained_marks: float, total_marks: float) -> dict:
    """Calculate percentage from obtained marks and total marks.

    Args:
        obtained_marks: Marks obtained by the student.
        total_marks: Maximum possible marks.

    Returns:
        A dictionary with obtained marks, total marks, percentage, and result status.
    """
    logger.info(
        "calculate_percentage called: obtained_marks=%s, total_marks=%s",
        obtained_marks,
        total_marks,
    )

    # --- Type validation ---
    if not isinstance(obtained_marks, (int, float)) or isinstance(obtained_marks, bool):
        raise ValueError("obtained_marks must be a number.")
    if not isinstance(total_marks, (int, float)) or isinstance(total_marks, bool):
        raise ValueError("total_marks must be a number.")

    # --- Business rule validation ---
    if total_marks <= 0:
        raise ValueError("total_marks must be greater than zero.")
    if obtained_marks < 0:
        raise ValueError("obtained_marks cannot be negative.")
    if obtained_marks > total_marks:
        raise ValueError("obtained_marks cannot exceed total_marks.")

    # --- Calculation ---
    percentage = round((obtained_marks / total_marks) * 100, 2)

    status = "Pass" if percentage >= 33 else "Fail"

    result = {
        "obtained_marks": obtained_marks,
        "total_marks": total_marks,
        "percentage": percentage,
        "result_status": status,
    }

    logger.info("calculate_percentage result: %s", result)
    return result


if __name__ == "__main__":
    import os
    port = int(os.getenv("PORT", "10000"))
    logger.info("omencp MCP server starting on port %s...", port)
    mcp.run(transport="streamable-http", host="0.0.0.0", port=port)
