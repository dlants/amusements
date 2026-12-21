---
title: A design exploration of cognitive offloading during AI use
shortUrl: cognitive-offloading
publishDate: "2026-09-27"
tags: ["tech", "education"]
draft: true
---

Earlier this year, the Anthropic Safety Fellows Program released a [study](https://arxiv.org/abs/2601.20245) on the interaction between AI use and learning. Developers completed tasks using an unfamiliar to them async Python library, with and without AI assistance. They were then evaluated on their conceptual understanding of the library without AI assistance. The group of developers who used AI scored worse on the post-test than the group who didn't use AI. The authors observed variance within the AI group: participants who asked conceptual questions and attended to their understanding while working on the task scored significantly better than those who just got the agent to do the task. The authors write:

> We find that AI use impairs conceptual understanding, code reading, and debugging abilities, without delivering significant efficiency gains on average. Participants who fully delegated coding tasks showed some productivity improvements, but at the cost of learning the library.

This area of inquiry is still in its infancy. This is a small sample of developers recruited from a crowd-worker platform, being observed in a single interaction that lasted less than an hour. There is no way to establish causality: a likely interpretation of the variance in the AI group is that more skilled software engineers engaged with the AI differently and also scored better on the test. However, this does fit with my understanding of this space. As Kahneman described in [Thinking, Fast and Slow](https://en.wikipedia.org/wiki/Thinking,_Fast_and_Slow), we have two systems for engaging with the world. System 1 is fast, heuristic driven and largely unconscious. System 2 does deliberate, systematic thinking, and as such it is expensive and requires conscious effort. It's not surprising that while leveraging AI to do tasks, a developer would be prone to disengage.

# UI impact on user behavior

Subtle differences in interfaces and defaults can have a profound effect on user behavior, and currently many AI interfaces steer users away from engaging with understanding what the agent is doing.

Suppose you're using AI to complete a task, and you notice something you don't understand: an unfamiliar term, or a decision that you don't follow. You want to follow up with the agent to better understand what's happening. The default interaction, like Claude's web UI, will let you "Reply" to a piece of text, which inserts your question into the same thread. I think this discourages the user from addressing their understanding for several reasons:

- When a thread has already moved on, forcing the agent to return to an earlier topic feels jarring from a conversational point of view.
- The user may want to explore multiple topics or ask followup questions. This pollutes the main thread, and the user may not want to sacrifice the context they've built up.
- When exploring multiple topics or follow-up conversations, it can be challenging to stay organized within a single linear thread.
- The system prompt and all of the context in the main thread up to this point is oriented around task completion. This doesn't set the agent up to attend to the user's understanding.

There have been a few attempts at improving upon this default pattern. Claude Code's `/btw` doesn't sacrifice the main context, but only provides an ephemeral space which doesn't leave room for follow up questions. Codex's `/side` gives you a full dedicated side thread, and you can also spawn as many side threads to the main conversation as you like. However, the context given to that conversation is opaque, and you cannot spawn a side thread from inside a side thread. The pi harness offers one the ability to

## a space for understanding

I experimented with some designs that would help the user more in this moment. I ended up building a [browser UI demo](<TK add edulab link>). I liked the interaction, so I then built it into my AI harness, [magenta.nvim](<TK link to magenta docs about it>). In this approach, you can open a reflection thread off of any text in a thread. The thread gets a dedicated system prompt pointed at the user's understanding, the conversation up to selected message and is seeded with a user message explaining what the user selected. These are first class threads with all the same affordances as task threads: so the user can select text in the reflection thread and spawn a nested reflection, forming a reflection tree.

<TK: screen recording of the browser demo.>

This addresses the points I raised earler:

- The thread is anchored at a specific point in the conversation which removes the friction of returning the agent to an earlier framing of the concept in question.
- We get a dedicated thread for reflection, so we don't have to sacrifice our task thread to engage in improving our understanding. We can also branch multiple times off the same thread, and branch off of subthreads as well.
- The branches are naturally anchored in the conversations, which provides a natural way to organize the conversations and navigate between them.
- The reflection threads get a dedicated system prompt, and wrap the thread history in clear marks so the agent approaches that thread from the perspective of helping the user attend to their understanding rather than task completion.

# giving the agent a model of the learner

When the user creates a reflection thread, we know that they are intending to attend to their understanding. We are priming the agent to address that via its system prompt, but can we do more?

When I try to explain something to another engineer, I have a mental model of their understanding of the topic. This mental model informs how I approach the interaction. I might modify my language to put things in terms that the engineer already knows, or use an analogy to a system they are already familiar with. I might check their understanding in an area where I feel they might have a misconception. So can we give the agent some representation of the user's mental model, and would that make the agent's responses more useful to the user?

There's evidence that just prompting doesn't get you there. In one study, [removing critical learner-context information barely changed LLM tutoring output](https://arxiv.org/abs/2604.08263) (cited there from Borchers & Shou 2025), and LLMs asked to track mastery produced unstable estimates, because they don't build an explicit, persistent model of the learner. This is where I think it's useful to combine LLMs with symbolic structures, something I've been exploring in my [coding harness](https://github.com/dlants/magenta.nvim) work. I used two techniques.

**Symbolic representations the agent manipulates through tools.** In the prototype, the agent maintains a [knowledge graph](https://github.com/dlants/edulab/blob/main/packages/frontend/graph.ts#L15) of the user's understanding. Working through graph tools forces the agent to make several decisions explicit: how to split the domain into nodes, how the nodes relate, and for each node, a description of the concept, a description of the user's understanding of it (with supporting evidence), and a score. We can also constrain how the agent _reads_ the graph, for example by making it traverse nodes and edges, which imposes a particular pattern of attention.

**Code-driven orchestration of threads.** I borrowed this from Claude workflows. [runThread](https://github.com/dlants/edulab/blob/main/packages/frontend/thread.ts#L183) exposes an agent thread as an async function: you provide the system prompt, tools and a yield schema, and the thread runs unsupervised and returns structured data. Here I use it to loop the agent's attention over each user utterance and update the graph from it.

<TK: screenshot or short recording. A reflection thread where the graph-update transcript and summary appear under a user message. Then the graph itself, with a node expanded to show description, understanding, evidence and score.>

<TK: screenshot of the "Give me some ideas about what I can explore" prompt and its output.>

The graph also enables interactions that would be hard otherwise. Novices often lack the domain expertise to direct their own attention productively, which is what the "give me some ideas about what I can explore" prompt is aimed at. And the graph is something you can show the user. There's a 30 year research tradition around [open learner models](https://link.springer.com/chapter/10.1007/978-3-642-14363-2_15) that reflect a learner's knowledge back to them to encourage self-monitoring and reflection. I show the update transcript under each reflection message as a way of nudging the user to look at it.

The use I find most interesting involves a mentor. When I've mentored people, I would love to see a graph like this generated from a week of my mentee's work. It could be a conversation starter during a check-in. I could find nodes I think are important where the mentee seems shaky, and follow the evidence links back to the transcripts worth reviewing together. I could also edit the graph: sketch out the domain I want them to learn, or rewrite descriptions to point their attention at something specific, which would in turn change how the agent interacts with them during the week. There's some [evidence](https://link.springer.com/chapter/10.1007/11774303_42) that learners are less comfortable editing these models directly than you might hope, which is another argument for making the mentor a co-author rather than handing the graph to the novice.

## ambiguity is a feature

Historically, knowledge graphs in tutoring systems like [Carnegie Learning](https://www.carnegielearning.com/)'s were painstakingly constructed by domain experts, because the software's behavior was driven deterministically by the graph. With LLMs we don't need that. I let the model create nodes from the task context and loosely attach text to each one. A domain expert might scoff: these concepts aren't independent, this node should be split, and so on. But it doesn't matter how clean the boundaries are if the artifact helps the mentor/mentee relationship, or helps the LLM give better responses. Both ends of the pipeline are fuzzy, so the intermediate representation can be fuzzy too.

I'm also wary of framing this as a staged pipeline: first derive an accurate model of the learner, then drive interventions from it. Modeling human understanding is hard, and a score on a node is not a measurement of someone's mind. I think of these representations as ambiguous and malleable, useful to the extent that they change behavior for the better. I'm not attached to the graph either. A bucket of documents or a single document might work just as well, and edges could be replaced with embeddings. The point is the general toolkit: symbolic structure that shapes the LLM's attention, without having to be correct in the old expert-system sense.

## how would we know?

That looseness puts all the weight on evaluation. Does the graph actually help the agent attend to the user's understanding? Does seeing it help users direct their own learning?

I'd start small and subjective. The team building the thing can spot-check transcripts; I can tell whether an agent is being useful to a junior engineer. Once obvious flaws stop jumping out, bring in more raters, such as senior engineers with mentoring experience, and eventually people from other domains. With a corpus of human ratings, you can check whether a prompted model matches human inter-rater agreement, and use it to scale up evaluation and build automated improvement loops (watching for a model that agrees on average but disagrees in a biased direction). Only after individual interactions look right does it make sense to run longitudinal studies, which are what really matter, since learning happens slowly and novelty wears off.

A cheaper process measure is the one from the Anthropic study: how often do users engage reflectively, by asking for rationale, challenging the agent, or asking to be quizzed? If the tool makes that behavior more frequent, that's at least a signal.

# warnings

## the history of edtech

Efforts to help people learn with technology have a long history of failure. See [Audrey Watters](https://hackeducation.com/)' writing and her book [Teaching Machines](https://teachingmachin.es/), or education historian [Larry Cuban](https://larrycuban.wordpress.com/). New technology has been proclaimed revolutionary for education many times, and it mostly didn't pan out, because people started with the technology and bent education into whatever shape the technology could solve.

We have to start from the complexity of teaching and learning instead. Our technology may have very little to do with what's actually in the way. We might offer people chat tutors when what they need is someone who [cares about them](https://danmeyer.substack.com/p/five-friends-make-school-matter-to), or a workplace that treats them with dignity.

## motivation and other people

Learning means wading through confusion, and sustaining that kind of effortful attention requires motivation that the user has to bring. The tool can lower the cost of engaging, but it can't make someone want to. Every intervention I described is something the user opts into. That's the answer to the C heap user: we can offer an invitation, but they have to accept it.

Context matters too. A support agent measured on ticket throughput is unlikely to want to deepen their understanding, and a system pushing them to "grow their capabilities" may just make a hostile workplace worse.

And honestly, the idea of people improving their domain knowledge by interacting only with an agent feels pretty depressing to me. I suspect it would feel demotivating to users too. One of the main ways we find motivation to learn is through relationships with people who care about our progress. Users have peers, mentors and coworkers, and a good system should look for ways to bring those people into the loop rather than replace them. That's part of why the mentor use case appeals to me.

# who are we tuning for?

I wanted to get a feel for how people actually use these tools for work. I had an agent sample long, multi-turn conversations from the [WildChat-1M](https://huggingface.co/datasets/allenai/WildChat-1M) dataset of real ChatGPT logs, and suggest threads for me to read. That turned out to be really valuable. Three examples stuck with me.

In one thread, a user seems to be pasting a C programming assignment (heap file block storage) into the chat and asking the agent to implement it. This user shows no interest in their own understanding. Things like this are humbling, and they represent how a lot of people really approach educational tools. Is there anything we can do to get this user to engage in a learning process? What is our role here? How would they react if the agent said "to help you grow your capabilities, I think you should implement this part yourself"?

In another, a user is building a Django event app. They're genuinely invested in getting it working, but their comprehension of what's happening is pretty low. Mostly they paste errors back to the agent.

In a third, a user designing a RAG system (ColBERT, RAPTOR) shows a lot of awareness of their own understanding and a sophisticated approach to learning. They repeatedly ask the agent to "review" and restate, keeping the relevant information at the top of both their own head and the context window. This is a power user. The best we can do is probably stay out of their way, or notice where the product is getting in their way.

That's three very different relationships to learning, from about a hundred transcripts. If I were doing this properly I'd spend a lot more time here, starting with concrete transcripts and working up through descriptive statistics and more abstract ways of looking at the problem. Any tuning of the reflection space has to be checked against real people like these, not against my intuition.

## surveillance

A system that records everything a person does and distills it into artifacts is a surveillance system, in fact if not in intent. There's a lot of potential for abuse: an artifact like the knowledge graph could be used to algorithmically evaluate and fire employees (see Cathy O'Neil's [Weapons of Math Destruction](https://en.wikipedia.org/wiki/Weapons_of_Math_Destruction)). My prototype updates the graph on every interaction without asking, which is fine for a throwaway demo and not fine for anything real. Participation should be elective and explicit: the user opts in, can see everything the system holds about them, and controls how it's shared, edited or deleted.

There's a second-order cost as well. Knowing you're being recorded changes your behavior. I've caught myself second-guessing my prompts when I knew someone else would read the transcripts ("does asking this make me look bad as an engineer?"). That's exactly the wrong effect for a tool meant to encourage people to admit what they don't understand.
