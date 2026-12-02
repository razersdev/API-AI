
from services.memory_service import (
    create_memory,
    get_memory,
    retrieve_memories,
    update_memory,
    delete_memory,
)


def test_create_memory(db_session):
    memory = create_memory(
        db=db_session,
        content="Belajar FastAPI",
        category="knowledge",
        importance=3,
    )

    assert memory is not None
    assert memory.content == "Belajar FastAPI"
    assert memory.importance == 3


def test_get_memory(db_session):
    memory = create_memory(
        db=db_session,
        content="Testing Memory",
        category="project",
        importance=3,
    )

    retrieved = get_memory(
        db=db_session,
        memory_id=memory.id,
    )

    assert retrieved is not None
    assert retrieved.id == memory.id


def test_retrieve_memories(db_session):
    create_memory(
        db=db_session,
        content="Belajar FastAPI",
        category="knowledge",
        importance=3,
    )

    memories = retrieve_memories(
        db=db_session,
        keyword="FastAPI",
    )

    assert len(memories) >= 1
    assert any(memory.content == "Belajar FastAPI" for memory in memories)


def test_update_memory(db_session):
    memory = create_memory(
        db=db_session,
        content="Belajar FastAPI",
        category="knowledge",
        importance=3,
    )

    updated = update_memory(
        db=db_session,
        memory_id=memory.id,
        content="Belajar FastAPI Advanced",
        importance=5,
    )

    assert updated is not None
    assert updated.content == "Belajar FastAPI Advanced"
    assert updated.importance == 5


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
    assert get_memory(
        db=db_session,
        memory_id=memory.id,
    ) is None
