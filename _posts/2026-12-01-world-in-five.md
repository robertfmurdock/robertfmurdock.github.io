---
layout: post
title: World in Five
date: 2026-12-01
description: >-
  Thoughts on software development in five years, AI, and the responsibility
  of shepherding trustworthy software.
image: assets/images/world-in-five.jpg
tags:
- ai
- software-engineering
---

Alright, I want to write more, and the way I'm going to attempt this is to give myself some basic prompts and respond to them.

So with that in mind, understand that I'm not going to be the most *studied* or *considered* as to the specifics, but this is attitudinally where I am, for better or for worse. I'm not trying to throw out hot takes or be controversial, but just kind of work through things a little bit on stage. Maybe it'll be useful! Likely not! But that's alright, it's good practice either way.

### The Question

What do you think software development will look like in five years?

### Respond Fool!

I won't pretend I haven't thought about this - I think everyone in the industry is wondering this at some level. And prophets are a dime a dozen right now, positively leaking confidence all over LinkedIn and whatever furniture they're sitting on. 

I doubt the confidence.

But there's a lot moving right now! And it's pretty easy to talk yourself into a sequence of events along the lines of: 

- software developers are required to write code
- Modern AIs are able to write code
- software developers are required to coach the AIs into writing good code
- Modern AIs can reproduce the software developer coaching of AIs
- software developers are required to provide meaningful requirements
- Modern AIs can generate meaningful requirements

and so on and so on. Motte and bailey and bailey and bailey and bailey and bailey.

### But you think that won't happen?

Well... not exactly. A *lot* of it absolutely will happen. What's interesting is the parts that slip through the gaps.

Think of it as a nutritional problem: yes, you can go from starving to getting all your calories from rice. And that's awesome! You've turned around a terrible situation and resolved it!

But you've also uncovered a new set of problems - the problems of abundance. Are you getting enough iron from your diet? Potassium? Other essentials?

### Code was Never the Bottleneck

"Code was Never the Bottleneck" has sort of become a slogan in some quarters, and I think it’s mostly true, although like all slogans, it loses some nuance. The challenge that I've seen most of my career has been it's easy to throw money and bodies and *more and more code* at a problem and still not solve it! In fact, this continues to be the norm for most software projects. I'm not saying nothing gets done - there are plenty of local problems that get solved - but problems that actually are root-and-branch connected to business value and revenue drivers are usually abstracted away so far that "it's somebody else's problem"... and those people only have the blunt "MORE MONEY MORE BODIES MORE CODE" tools for solving it available to them.

So what's changed? We've made it cheaper than ever to add more code. Crazy cheap. But the root problem has always been discernment.

How do we choose what to build, and how do we ensure that it's solving the problem?

### So What are the Nutrients?

I'm happy to speculate, but ultimately I think this is the sort of thing that the market negotiates out. Ultimately it'll be a balance between what professionals advocate for, or "this is what the buyer should care about", and what the buyer actually values "this is what I'm willing to pay for".

Having been in the Agile adjacent world most of my career, this is a known distinction - there are customers who are only willing to pay the lowest market rate and don't particularly care about quality - a commodities market - and there are other customers who care tremendously about quality and are willing to pay extra for it.

The challenge is and has always been: how do you distinguish what *quality* means in this new world, and how can you demonstrate it to a customer in a way that can't be faked? Build trust?

### Shepherds

In my gut, I think that software developers are going to be moving into a shepherding role rather than a building role. We have always been the seat of authority and responsibility as to whether or not the system will work, is secure, and can be trusted by people without our level of expertise.

That responsibility is going to become a *LOT* more stark. Everyone can, and is, producing software. But is it safe to share? Able to be updated? Going to balloon in expenses?

Software professionals know to ask these questions, and more importantly, how to navigate the answers. This is going to be critical, and the navigation is going to be difficult to automate. Huge, huge swathes of this will be able to be adopted by Modern AIs, for things that are consistent. But I suspect, there will still constantly be gaps, compromises that the AIs talk themselves into making, and things that need to be probed and inspected to ensure, drumroll please, quality.

### Wishing Well

Modern AI development is going to become more and more self-sufficient, and the difference between hobbyist software and professional-grade software is going to be the ability to produce software that is safe, stable, secure, and changeable without breaking existing features. Same as ever. But the interface is going to be closer to praying to the spirits in the well, and pulling out water, over and over until things are refined.

In practice, I expect that means that software developers will need to have a number of high-quality signals that they depend on to see that the system works as intended in a variety of ways. And everyone is sort of struggling with the best way to do this.

My own experiments in this regard boil down to - continue to read code, particularly test code. I want to be able to zoom to a number of different levels and see assurance that the system works as intended, via clear and easy to understand code that doesn't have an extra level of interpretation to it.

That's boiling down to stronger architectural principles, clear and minimal layering, and focusing on only writing tests *worth reading* that provide stability.

### Finally

Life is a trust fall. We don't know where we're going to end up. I have some level of faith that I'll be able to make it through this time of change on my feet. But maybe not!

If not, at least we're in this together, reader.

Yes reader, I know you're a machine. That's ok. I still love you.

---

Image: *Flock of Sheep Surprised by the Storm* (1839) by Eugène Verboeckhoven. Public domain, via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Schafherde_mit_Hirte_bei_aufziehendem_Gewitter_(1839).jpg).
