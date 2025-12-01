from agent_orchestrator import AgenticRAG


def run_query(q):
    agent = AgenticRAG()
    return agent.answer(q)


if __name__ == '__main__':
    import sys
    q = ' '.join(sys.argv[1:]) if len(sys.argv) > 1 else input('Query: ')
    print(run_query(q))