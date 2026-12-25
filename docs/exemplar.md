---
verification: dual-accepted
confidence: high
topic_group: Design infrastructure solutions
topic: Compute
key: c4
retired: Windows Server 2019 node pools left AKS support on 1 March 2026
note: Learn limits virtual nodes to Linux, so the exam bank's key can't serve Windows pods.
---
### exp c1
<b>Different layer: the horizontal pod autoscaler adds pods, and pods still need somewhere to run.</b> It raises or lowers the number of pod replicas (identical copies of your container) as demand moves. Once the nodes are full, the extra replicas sit waiting, so on its own it never touches <i>the time required to provision compute resources</i>.
### exp c2
<b>The source's key marks this, and this bank accepts it too.</b> Virtual nodes send pods to Azure Container Instances (serverless containers with no VM to boot), which is why they look perfect for speed. Microsoft Learn, however, says <q>Virtual nodes are only supported with Linux pods and nodes.</q> The stem asks for <i>Windows Server containers</i>, so they can't run there.
### exp c3
<b>Wrong kind of answer: a Kubernetes version is a prerequisite, and it doesn't scale anything.</b> The version decides which features and node images a cluster may use. You still have to turn on something that adds capacity, so this can't satisfy <i>Support autoscaling for Windows Server containers</i>.
### exp c4
<b>Correct: Microsoft Learn backs this, because it grows the node pool that Windows pods actually run on.</b> The cluster autoscaler watches for pods that can't be placed and adds VM nodes to the pool until they fit, then removes idle ones. Windows containers run on Windows node pools (groups of identical VMs), so this is the option that scales them.
### answer
**The cluster autoscaler.** Windows pods need Windows nodes, and the cluster autoscaler is the option that adds those nodes when pods are stuck waiting. Virtual nodes would start pods faster, but they only take Linux pods, so the Windows requirement removes them.

⚖️ **Two answers accepted.** The exam bank keys virtual nodes, the fastest scale-out AKS offers. Microsoft Learn limits them to Linux, which backs the cluster autoscaler for this stem. The bank's key also scores here in case an exam still uses it.
### walkthrough
#### Start here

Your app runs in **containers**, and Azure Kubernetes Service (AKS) keeps them running. Each running copy of the app is a **pod**. Pods need somewhere to sit, and that's a **node**, an ordinary VM. Nodes come in groups called **node pools**. Every VM in a pool has the same size and the same operating system, Windows or Linux.

When traffic grows, you need more copies of the app, and more copies need more room. So scaling happens twice: more pods, then more nodes for them to sit on.

#### What AKS scaling is

AKS has a separate tool for each half, plus a shortcut. One tool adds pods. One adds nodes. The shortcut skips nodes altogether.

Picture a restaurant. Pods are the diners and nodes are the tables. One tool lets more diners in. Another carries in extra tables when people are left standing. The shortcut is a deal with the café next door: seats are ready at once, but that café only serves Linux guests.

#### How it works

1. **The horizontal pod autoscaler adds pods.** It compares live demand, such as CPU use, with a target you set, and changes the number of copies to match. It has no control over VMs. If the pool has no free room, the new pods wait.
2. **The cluster autoscaler adds nodes.** It looks for exactly those waiting pods. When it finds some, it adds VMs to the node pool, and the pods start once the new VMs are ready. It works for Windows and Linux pools alike.
3. **New VMs take time.** A VM has to start before it can take pods, and that can take several minutes. That's fine for a steady climb and slow for a sudden spike.
4. **Virtual nodes skip the wait.** They run pods in Azure Container Instances, a service with no VM to boot, and you pay per second while the pods run. The built-in version takes Linux pods only.

#### Don't mix it up with

- **Virtual Kubelet ACI provider.** An open-source add-on that you install yourself. It can send Windows containers to Container Instances. The built-in virtual nodes can't, so read an option's wording closely.
- **A Kubernetes version.** It decides which features a cluster may use. It adds no capacity, so you still have to switch on something that does.

#### Back to this question

Two requirements pull in opposite directions. <i>Minimize the time required to provision compute resources</i> points at virtual nodes, the fastest way to add capacity, and that's the answer the exam bank keys. <i>Windows Server containers</i> decides what that capacity has to run. Learn limits virtual nodes to Linux pods, so they can't host this workload. The cluster autoscaler is the option that adds room for Windows pods, and it's the answer Learn supports.

#### Also tested

- **Use both autoscalers together.** One adds pods, the other adds nodes for them.
- **You set the cluster autoscaler's range.** You switch it on per node pool with a minimum and a maximum count, which also caps your bill.
- **Virtual nodes need Azure CNI.** They also can't use persistent volumes.
- **Windows Server 2019 is gone from AKS.** Its node pools lost support on 1 March 2026.
### exam
> **Check the operating system before you compare speed.**

**Clue → answer**

- <i>Windows Server containers</i> + autoscaling → **cluster autoscaler**
- Linux pods + the fastest scale-out → **virtual nodes**
- only the number of pods changes → **horizontal pod autoscaler**

**First move.** Cross out the Kubernetes version and the pod autoscaler. Neither adds compute.

**The trap.** Virtual nodes are the fastest way to scale, so they look right for <i>Minimize the time</i>. They can't run a Windows pod.

**In the exam.** Pick the cluster autoscaler for a Windows workload: Learn backs it. If an option says Virtual Kubelet ACI, that one does take Windows containers.
### sources
- [Create and configure an Azure Kubernetes Services (AKS) cluster to use virtual nodes](https://learn.microsoft.com/en-us/azure/aks/virtual-nodes)
- [Azure Kubernetes Service (AKS) scaling overview — HPA, VPA, Cluster Autoscaler, and KEDA](https://learn.microsoft.com/en-us/azure/aks/concepts-scale)
- [Cluster autoscaling in Azure Kubernetes Service (AKS) overview](https://learn.microsoft.com/en-us/azure/aks/cluster-autoscaler-overview)
- [AKS Frequently Asked Questions](https://learn.microsoft.com/en-us/azure/aks/faq)
