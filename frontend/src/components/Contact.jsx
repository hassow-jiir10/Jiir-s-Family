import React, { useState } from 'react';
import { Mail, Phone, MapPin, Clock, Send, Calculator } from 'lucide-react';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Button } from './ui/button';
import { Input } from './ui/input';
import { Textarea } from './ui/textarea';
import { Label } from './ui/label';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from './ui/select';
import { Tabs, TabsContent, TabsList, TabsTrigger } from './ui/tabs';
import { toast } from 'sonner';
import axios from 'axios';
import { contactInfo } from '../mock';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

export const Contact = () => {
  const [contactFormData, setContactFormData] = useState({
    name: '',
    email: '',
    phone: '',
    message: ''
  });

  const [quoteFormData, setQuoteFormData] = useState({
    name: '',
    email: '',
    phone: '',
    project_type: '',
    budget: '',
    timeline: '',
    description: ''
  });

  const [isSubmittingContact, setIsSubmittingContact] = useState(false);
  const [isSubmittingQuote, setIsSubmittingQuote] = useState(false);

  const handleContactSubmit = async (e) => {
    e.preventDefault();
    setIsSubmittingContact(true);
    
    try {
      const response = await axios.post(`${API}/contact`, contactFormData);
      if (response.data.success) {
        toast.success(response.data.message);
        setContactFormData({ name: '', email: '', phone: '', message: '' });
      } else {
        toast.error(response.data.message || 'Failed to send message');
      }
    } catch (error) {
      console.error('Contact form error:', error);
      toast.error(error.response?.data?.message || 'Failed to send message. Please try again.');
    } finally {
      setIsSubmittingContact(false);
    }
  };

  const handleQuoteSubmit = async (e) => {
    e.preventDefault();
    setIsSubmittingQuote(true);
    
    try {
      const response = await axios.post(`${API}/quote`, quoteFormData);
      if (response.data.success) {
        toast.success(response.data.message);
        setQuoteFormData({ name: '', email: '', phone: '', project_type: '', budget: '', timeline: '', description: '' });
      } else {
        toast.error(response.data.message || 'Failed to submit quote request');
      }
    } catch (error) {
      console.error('Quote request error:', error);
      toast.error(error.response?.data?.message || 'Failed to submit quote request. Please try again.');
    } finally {
      setIsSubmittingQuote(false);
    }
  };

  return (
    <section id="contact" className="py-24 bg-gradient-to-b from-gray-50 to-white">
      <div className="container mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section Header */}
        <div className="max-w-3xl mx-auto text-center mb-16">
          <div className="inline-flex items-center gap-2 bg-amber-100 rounded-full px-4 py-2 mb-4">
            <Mail className="w-4 h-4 text-amber-600" />
            <span className="text-amber-800 text-sm font-semibold">Get In Touch</span>
          </div>
          <h2 className="text-4xl md:text-5xl font-bold text-gray-900 mb-6">
            Let's Start Building Together
          </h2>
          <p className="text-lg text-gray-600">
            Have a project in mind? We'd love to hear from you. Send us a message or request a quote.
          </p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8 mb-12">
          {/* Contact Info Cards */}
          <Card className="border-2 border-gray-100 hover:border-amber-200 transition-all duration-300 hover:shadow-xl">
            <CardContent className="p-6 text-center">
              <div className="bg-amber-100 w-14 h-14 rounded-xl flex items-center justify-center mx-auto mb-4">
                <Mail className="w-7 h-7 text-amber-600" />
              </div>
              <h3 className="font-bold text-gray-900 mb-2">Email Us</h3>
              <p className="text-gray-600">{contactInfo.email}</p>
            </CardContent>
          </Card>

          <Card className="border-2 border-gray-100 hover:border-amber-200 transition-all duration-300 hover:shadow-xl">
            <CardContent className="p-6 text-center">
              <div className="bg-amber-100 w-14 h-14 rounded-xl flex items-center justify-center mx-auto mb-4">
                <Phone className="w-7 h-7 text-amber-600" />
              </div>
              <h3 className="font-bold text-gray-900 mb-2">Call Us</h3>
              <p className="text-gray-600">{contactInfo.phone}</p>
            </CardContent>
          </Card>

          <Card className="border-2 border-gray-100 hover:border-amber-200 transition-all duration-300 hover:shadow-xl">
            <CardContent className="p-6 text-center">
              <div className="bg-amber-100 w-14 h-14 rounded-xl flex items-center justify-center mx-auto mb-4">
                <MapPin className="w-7 h-7 text-amber-600" />
              </div>
              <h3 className="font-bold text-gray-900 mb-2">Visit Us</h3>
              <p className="text-gray-600">{contactInfo.address}</p>
            </CardContent>
          </Card>
        </div>

        {/* Forms Section */}
        <div className="max-w-4xl mx-auto">
          <Tabs defaultValue="contact" className="w-full">
            <TabsList className="grid w-full grid-cols-2 mb-8">
              <TabsTrigger value="contact" className="text-lg">
                <Mail className="w-4 h-4 mr-2" />
                Contact Form
              </TabsTrigger>
              <TabsTrigger value="quote" className="text-lg">
                <Calculator className="w-4 h-4 mr-2" />
                Request Quote
              </TabsTrigger>
            </TabsList>

            {/* Contact Form */}
            <TabsContent value="contact">
              <Card className="border-2 border-gray-100">
                <CardHeader>
                  <CardTitle className="text-2xl">Send Us a Message</CardTitle>
                </CardHeader>
                <CardContent>
                  <form onSubmit={handleContactSubmit} className="space-y-6">
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                      <div className="space-y-2">
                        <Label htmlFor="contact-name">Full Name *</Label>
                        <Input
                          id="contact-name"
                          placeholder="John Doe"
                          value={contactFormData.name}
                          onChange={(e) => setContactFormData({ ...contactFormData, name: e.target.value })}
                          required
                          className="border-2 focus:border-amber-500"
                        />
                      </div>
                      <div className="space-y-2">
                        <Label htmlFor="contact-email">Email *</Label>
                        <Input
                          id="contact-email"
                          type="email"
                          placeholder="john@example.com"
                          value={contactFormData.email}
                          onChange={(e) => setContactFormData({ ...contactFormData, email: e.target.value })}
                          required
                          className="border-2 focus:border-amber-500"
                        />
                      </div>
                    </div>
                    <div className="space-y-2">
                      <Label htmlFor="contact-phone">Phone Number</Label>
                      <Input
                        id="contact-phone"
                        type="tel"
                        placeholder="+1 (555) 123-4567"
                        value={contactFormData.phone}
                        onChange={(e) => setContactFormData({ ...contactFormData, phone: e.target.value })}
                        className="border-2 focus:border-amber-500"
                      />
                    </div>
                    <div className="space-y-2">
                      <Label htmlFor="contact-message">Message *</Label>
                      <Textarea
                        id="contact-message"
                        placeholder="Tell us about your project..."
                        value={contactFormData.message}
                        onChange={(e) => setContactFormData({ ...contactFormData, message: e.target.value })}
                        required
                        rows={6}
                        className="border-2 focus:border-amber-500 resize-none"
                      />
                    </div>
                    <Button
                      type="submit"
                      disabled={isSubmittingContact}
                      className="w-full bg-amber-600 hover:bg-amber-700 text-white py-6 text-lg transition-all duration-300 hover:scale-105"
                    >
                      {isSubmittingContact ? 'Sending...' : 'Send Message'}
                      <Send className="ml-2 w-5 h-5" />
                    </Button>
                  </form>
                </CardContent>
              </Card>
            </TabsContent>

            {/* Quote Request Form */}
            <TabsContent value="quote">
              <Card className="border-2 border-gray-100">
                <CardHeader>
                  <CardTitle className="text-2xl">Request a Project Quote</CardTitle>
                </CardHeader>
                <CardContent>
                  <form onSubmit={handleQuoteSubmit} className="space-y-6">
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                      <div className="space-y-2">
                        <Label htmlFor="quote-name">Full Name *</Label>
                        <Input
                          id="quote-name"
                          placeholder="John Doe"
                          value={quoteFormData.name}
                          onChange={(e) => setQuoteFormData({ ...quoteFormData, name: e.target.value })}
                          required
                          className="border-2 focus:border-amber-500"
                        />
                      </div>
                      <div className="space-y-2">
                        <Label htmlFor="quote-email">Email *</Label>
                        <Input
                          id="quote-email"
                          type="email"
                          placeholder="john@example.com"
                          value={quoteFormData.email}
                          onChange={(e) => setQuoteFormData({ ...quoteFormData, email: e.target.value })}
                          required
                          className="border-2 focus:border-amber-500"
                        />
                      </div>
                    </div>
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                      <div className="space-y-2">
                        <Label htmlFor="quote-phone">Phone Number *</Label>
                        <Input
                          id="quote-phone"
                          type="tel"
                          placeholder="+1 (555) 123-4567"
                          value={quoteFormData.phone}
                          onChange={(e) => setQuoteFormData({ ...quoteFormData, phone: e.target.value })}
                          required
                          className="border-2 focus:border-amber-500"
                        />
                      </div>
                      <div className="space-y-2">
                        <Label htmlFor="quote-project-type">Project Type *</Label>
                        <Select
                          value={quoteFormData.project_type}
                          onValueChange={(value) => setQuoteFormData({ ...quoteFormData, project_type: value })}
                          required
                        >
                          <SelectTrigger id="quote-project-type" className="border-2 focus:border-amber-500">
                            <SelectValue placeholder="Select project type" />
                          </SelectTrigger>
                          <SelectContent>
                            <SelectItem value="residential">Residential Construction</SelectItem>
                            <SelectItem value="commercial">Commercial Building</SelectItem>
                            <SelectItem value="renovation">Renovation</SelectItem>
                            <SelectItem value="other">Other</SelectItem>
                          </SelectContent>
                        </Select>
                      </div>
                    </div>
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                      <div className="space-y-2">
                        <Label htmlFor="quote-budget">Budget Range</Label>
                        <Select
                          value={quoteFormData.budget}
                          onValueChange={(value) => setQuoteFormData({ ...quoteFormData, budget: value })}
                        >
                          <SelectTrigger id="quote-budget" className="border-2 focus:border-amber-500">
                            <SelectValue placeholder="Select budget range" />
                          </SelectTrigger>
                          <SelectContent>
                            <SelectItem value="50k-100k">$50,000 - $100,000</SelectItem>
                            <SelectItem value="100k-250k">$100,000 - $250,000</SelectItem>
                            <SelectItem value="250k-500k">$250,000 - $500,000</SelectItem>
                            <SelectItem value="500k+">$500,000+</SelectItem>
                          </SelectContent>
                        </Select>
                      </div>
                      <div className="space-y-2">
                        <Label htmlFor="quote-timeline">Expected Timeline</Label>
                        <Select
                          value={quoteFormData.timeline}
                          onValueChange={(value) => setQuoteFormData({ ...quoteFormData, timeline: value })}
                        >
                          <SelectTrigger id="quote-timeline" className="border-2 focus:border-amber-500">
                            <SelectValue placeholder="Select timeline" />
                          </SelectTrigger>
                          <SelectContent>
                            <SelectItem value="immediate">Immediate (1-3 months)</SelectItem>
                            <SelectItem value="short">Short-term (3-6 months)</SelectItem>
                            <SelectItem value="medium">Medium-term (6-12 months)</SelectItem>
                            <SelectItem value="long">Long-term (12+ months)</SelectItem>
                          </SelectContent>
                        </Select>
                      </div>
                    </div>
                    <div className="space-y-2">
                      <Label htmlFor="quote-description">Project Description *</Label>
                      <Textarea
                        id="quote-description"
                        placeholder="Please provide details about your project..."
                        value={quoteFormData.description}
                        onChange={(e) => setQuoteFormData({ ...quoteFormData, description: e.target.value })}
                        required
                        rows={6}
                        className="border-2 focus:border-amber-500 resize-none"
                      />
                    </div>
                    <Button
                      type="submit"
                      disabled={isSubmittingQuote}
                      className="w-full bg-amber-600 hover:bg-amber-700 text-white py-6 text-lg transition-all duration-300 hover:scale-105"
                    >
                      {isSubmittingQuote ? 'Submitting...' : 'Request Quote'}
                      <Calculator className="ml-2 w-5 h-5" />
                    </Button>
                  </form>
                </CardContent>
              </Card>
            </TabsContent>
          </Tabs>

          {/* Business Hours */}
          <Card className="mt-8 border-2 border-gray-100 bg-gradient-to-br from-amber-50 to-white">
            <CardContent className="p-6">
              <div className="flex items-center gap-4">
                <div className="bg-amber-100 p-3 rounded-xl">
                  <Clock className="w-6 h-6 text-amber-600" />
                </div>
                <div>
                  <h3 className="font-bold text-gray-900 mb-1">Business Hours</h3>
                  <p className="text-gray-600">{contactInfo.hours}</p>
                </div>
              </div>
            </CardContent>
          </Card>
        </div>
      </div>
    </section>
  );
};