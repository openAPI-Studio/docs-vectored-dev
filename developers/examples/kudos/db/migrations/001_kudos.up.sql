-- One row per person and block: the block's data key is (page, block).
CREATE TABLE kudos (
    page       TEXT   NOT NULL,
    block      TEXT   NOT NULL,
    user_id    BIGINT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    PRIMARY KEY (page, block, user_id)
);
