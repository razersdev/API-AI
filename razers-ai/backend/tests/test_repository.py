
from database.repository import (
    create_memory,
    get_memory_by_id,
    update_memory,
    delete_memory,
)


def test_create_memory(db_session):
    memory = create_memory(
        db=db_session,
        content="CRUD testing Razers AI",
        category="project",
        importance=5,
        source_conversation_id="test-crud-001",
    )

    assert memory.id is not None
    assert memory.content == "CRUD testing Razers AI"


def test_read_memory(db_session):
    memory = create_memory(
        db=db_session,
        content="Memory to read",
        category="project",
        importance=3,
    )

    retrieved = get_memory_by_id(
        db=db_session,
        memory_id=memory.id,
    )

    assert retrieved is not None
    assert retrieved.content == "Memory to read"


def test_update_memory(db_session):
    memory = create_memory(
        db=db_session,
        content="Original content",
        category="project",
        importance=3,
    )

    updated = update_memory(
        db=db_session,
        memory_id=memory.id,
        content="Updated content",
        category="knowledge",
        importance=4,
    )

    assert updated is not None
    assert updated.content == "Updated content"
    assert updated.category == "knowledge"
    assert updated.importance == 4


def test_delete_memory(db_session):
    memory = create_memory(
        db=db_session,
        content="Memory to delete",
        category="project",
        importance=3,
    )

    deleted = delete_memory(
        db=db_session,
        memory_id=memory.id,
    )

    assert deleted is True
    assert get_memory_by_id(
        db=db_session,
        memory_id=memory.id,
    ) is None


def test_read_nonexistent_memory(db_session):
    result = get_memory_by_id(
        db=db_session,
        memory_id=99999,
    )

    assert result is None


def test_update_nonexistent_memory(db_session):
    result = update_memory(
        db=db_session,
        memory_id=99999,
        content="Should not be saved",
    )

    assert result is None


def test_delete_nonexistent_memory(db_session):
    result = delete_memory(
        db=db_session,
        memory_id=99999,
    )

    assert result is False
