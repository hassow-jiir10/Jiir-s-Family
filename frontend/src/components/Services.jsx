import React from 'react';
import { Building2, Home, CheckCircle, ArrowRight } from 'lucide-react';
import { Card, CardContent } from './ui/card';
import { Button } from './ui/button';
import { servicesData } from '../mock';

export const Services = () => {
  const scrollToContact = () => {
    const element = document.getElementById('contact');
    if (element) element.scrollIntoView({ behavior: 'smooth' });
  };

  return (
    <section id="services" className="py-24 bg-white">
      <div className="container mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section Header */}
        <div className="max-w-3xl mx-auto text-center mb-16">
          <div className="inline-flex items-center gap-2 bg-amber-100 rounded-full px-4 py-2 mb-4">
            <Building2 className="w-4 h-4 text-amber-600" />
            <span className="text-amber-800 text-sm font-semibold">Our Services</span>
          </div>
          <h2 className="text-4xl md:text-5xl font-bold text-gray-900 mb-6">
            Construction Solutions for Every Need
          </h2>
          <p className="text-lg text-gray-600">
            From residential homes to commercial buildings, we deliver exceptional results with unmatched expertise.
          </p>
        </div>

        {/* Services Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-12">
          {servicesData.map((service, index) => (
            <Card
              key={service.id}
              className="group overflow-hidden border-2 border-gray-100 hover:border-amber-200 transition-all duration-500 hover:shadow-2xl"
            >
              {/* Service Image */}
              <div className="relative h-72 overflow-hidden">
                <img
                  src={service.image}
                  alt={service.title}
                  className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-110"
                />
                <div className="absolute inset-0 bg-gradient-to-t from-slate-900/90 via-slate-900/40 to-transparent"></div>
                <div className="absolute bottom-6 left-6">
                  <div className="flex items-center gap-3 mb-2">
                    {index === 0 ? (
                      <Home className="w-8 h-8 text-amber-400" />
                    ) : (
                      <Building2 className="w-8 h-8 text-amber-400" />
                    )}
                    <h3 className="text-2xl font-bold text-white">{service.title}</h3>
                  </div>
                </div>
              </div>

              <CardContent className="p-8">
                <p className="text-gray-600 mb-6 leading-relaxed">{service.description}</p>

                {/* Features List */}
                <div className="space-y-3 mb-6">
                  {service.features.map((feature, idx) => (
                    <div key={idx} className="flex items-start gap-3">
                      <CheckCircle className="w-5 h-5 text-amber-600 flex-shrink-0 mt-0.5" />
                      <span className="text-gray-700 font-medium">{feature}</span>
                    </div>
                  ))}
                </div>

                <Button
                  onClick={scrollToContact}
                  variant="outline"
                  className="w-full group border-2 border-amber-600 text-amber-600 hover:bg-amber-600 hover:text-white transition-all duration-300"
                >
                  Get Started
                  <ArrowRight className="ml-2 w-4 h-4 group-hover:translate-x-1 transition-transform duration-300" />
                </Button>
              </CardContent>
            </Card>
          ))}
        </div>

        {/* CTA Section */}
        <div className="bg-gradient-to-br from-amber-600 to-amber-700 rounded-3xl p-8 md:p-12 text-center shadow-2xl">
          <h3 className="text-3xl md:text-4xl font-bold text-white mb-4">
            Ready to Start Your Construction Project?
          </h3>
          <p className="text-xl text-amber-50 mb-8 max-w-2xl mx-auto">
            Let's discuss your vision and turn it into reality. Our team is ready to help you every step of the way.
          </p>
          <Button
            onClick={scrollToContact}
            size="lg"
            className="bg-white text-amber-600 hover:bg-gray-100 text-lg px-10 py-6 transition-all duration-300 hover:scale-105 shadow-xl group"
          >
            Request a Free Consultation
            <ArrowRight className="ml-2 w-5 h-5 group-hover:translate-x-1 transition-transform duration-300" />
          </Button>
        </div>
      </div>
    </section>
  );
};